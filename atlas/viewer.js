'use strict'
const $ = id => document.getElementById(id)
const frame = $('viewer'), canvas = $('world'), guide = $('guide'), about = $('about')
const plan = $('plan'), sound = $('track')
const RAD = Math.PI / 180
const clamp = (x,a,b) => Math.min(b, Math.max(a,x))
const pad = n => String(n).padStart(2,'0')
const place = id => places.find(p=>p.id === +id)
const setLabel = (el,t) => { el.title=t; el.setAttribute('aria-label',t) }
const changeIcon = (el,i) => el.querySelector('use').setAttribute('href','#'+i)
const allZones = {bridge:'桥与车站',town:'科伯恩街',mile:'皇家一英里',close:'台阶与石巷',station:'铁路街区',high:'山脊上空',crossing:'银行与图书馆',bow:'维多利亚街',stair:'巷道与石阶',terrace:'双层街道',court:'作家庭院',ridge:'皇家一英里',castle:'城堡广场',gate:'城堡门楼'}
let pose=places[0], loading=0, ready=false, az=0, el=0, zoom=1, screenW=1, screenH=1, span=1
let raf, timer, feedbackTime, settleTime, gesture=false, shouldNudge=true
let front=null, insert=null, requested=null
const glOpts = {alpha:false,antialias:false,depth:false,stencil:false,preserveDrawingBuffer:true}
let gl = canvas.getContext('webgl2',glOpts)
let drawPano, prepare
function projection(){
 const a=az*RAD, b=el*RAD
 const u=Math.sin(a),v=Math.cos(a),s=Math.sin(b),c=Math.cos(b)
 return [v,-u,0, -u*s,-v*s,c, u*c,v*c,s]
}
function renderGL(){
 const vs=`#version 300 es
 out vec2 point;
 void main() {
    vec2 uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
    point=uv*2.-1.;
    gl_Position=vec4(point,0.,1.);
 }`
 const fs=`#version 300 es
 precision highp float;
 uniform mat3 camera;
 uniform mat3 detail;
 uniform vec2 gate;
 uniform vec3 plate;
 uniform sampler2D street;
 uniform sampler2D longlens;
 in vec2 point;
 out vec4 colour;
 void main(){
    vec3 ray=normalize(camera*vec3(point*gate,1.));
    vec2 uv=vec2(0.5+atan(ray.x,ray.y)*0.15915494309,0.5-asin(clamp(ray.z,-1.,1.))*0.31830988618);
    vec2 dx=dFdx(uv),dy=dFdy(uv);
    dx.x-=round(dx.x);
    dy.x-=round(dy.x);
    vec3 rgb=textureGrad(street,uv,dx,dy).rgb;
    if (plate.x>0.){
      vec3 eye=ray*detail;
      vec2 st=(eye.xy/max(eye.z,0.00001)*plate.x-vec2(0.,plate.y))*vec2(1.,-plate.z)+.5;
      vec2 ramp=smoothstep(vec2(.0),vec2(.125),min(st,1.-st));
      rgb=mix(rgb,texture(longlens,clamp(st,0.,1.)).rgb,ramp.x*ramp.y*step(0.,eye.z));
    }
    colour=vec4(rgb,1.);
 }`
 const shader=(src,t)=>{
   let s=gl.createShader(t)
   gl.shaderSource(s,src);gl.compileShader(s)
   if (!gl.getShaderParameter(s,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s))
   return s
 }
 const pr=gl.createProgram()
 gl.attachShader(pr,shader(vs,gl.VERTEX_SHADER));gl.attachShader(pr,shader(fs,gl.FRAGMENT_SHADER))
 gl.linkProgram(pr)
 if (!gl.getProgramParameter(pr,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(pr))
 gl.useProgram(pr)
 const loc=s=>gl.getUniformLocation(pr,s)
 const un=Object.fromEntries(['camera','detail','gate','plate','street','longlens'].map(v=>[v,loc(v)]))
 const make=(i,name)=>{
    const tex=gl.createTexture()
    gl.activeTexture(gl.TEXTURE0+i)
    gl.bindTexture(gl.TEXTURE_2D,tex)
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([0,0,0,255]))
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,i ? gl.CLAMP_TO_EDGE : gl.REPEAT)
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE)
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR)
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR)
    gl.generateMipmap(gl.TEXTURE_2D);gl.uniform1i(un[name],i)
    return tex
 }
 const textures=[make(0,'street'),make(1,'longlens')]
 const limit=gl.getParameter(gl.MAX_TEXTURE_SIZE)
 function upload(i,pic){
   let src=pic
   if(pic.width>limit){
     src=document.createElement('canvas')
     src.width=limit;src.height=Math.round(pic.height*limit/pic.width)
     src.getContext('2d').drawImage(pic,0,0,src.width,src.height)
   }
   gl.activeTexture(gl.TEXTURE0+i)
   gl.bindTexture(gl.TEXTURE_2D,textures[i])
   gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,src)
   gl.generateMipmap(gl.TEXTURE_2D)
 }
 prepare=()=>{
   upload(0,front)
   if (insert){
     upload(1,insert)
     const {lens,shift,h}=pose.insert
     const a=pose.yaw*RAD,b=pose.pitch*RAD-Math.atan(36*shift/lens)
     const u=Math.sin(a),v=Math.cos(a),s=Math.sin(b),c=Math.cos(b)
     gl.uniformMatrix3fv(un.detail,false,[v,-u,0,-u*s,-v*s,c,u*c,v*c,s])
     gl.uniform3f(un.plate,lens/36,shift,1/h)
   }else gl.uniform3f(un.plate,0,0,0)
 }
 drawPano=()=>{
   let scale=Math.min(2,window.devicePixelRatio||1,Math.sqrt(7500000/(screenW*screenH)))
   const w=Math.round(screenW*scale),h=Math.round(screenH*scale)
   if(canvas.width!==w || canvas.height!==h){canvas.width=w;canvas.height=h;gl.viewport(0,0,w,h)}
   gl.uniformMatrix3fv(un.camera,false,projection())
   gl.uniform2f(un.gate,span,span*screenH/screenW)
   gl.drawArrays(gl.TRIANGLES,0,3)
 }
}
function renderSoftware(){
 const ctx=canvas.getContext('2d',{alpha:false})
 function sample(pic,maxWidth){
   const q=document.createElement('canvas')
   const w=q.width=Math.min(maxWidth,pic.width),h=q.height=Math.round(w*pic.height/pic.width)
   const cx=q.getContext('2d',{willReadFrequently:true})
   cx.drawImage(pic,0,0,w,h)
   const a=cx.getImageData(0,0,w,h).data
   q.width=q.height=1
   return {w,h,a}
 }
 let base,film
 prepare=()=>{base=sample(front,5120);film=insert?sample(insert,2560):null}
 function put(out,i,tex,u,v,k){
   const {w,h,a}=tex
   const x=u*w-.5,y=clamp(v*h-.5,0,h-1.001)
   const x0=Math.floor(x),y0=y|0,fx=x-x0,fy=y-y0
   const l=4*((x0+w)%w+y0*w),r=4*((x0+1)%w+y0*w),d=4*w
   for(let j=0;j<3;j++){
     const left=a[l+j]+(a[l+d+j]-a[l+j])*fy
     const right=a[r+j]+(a[r+d+j]-a[r+j])*fy
     out[i+j]=(left+(right-left)*fx)*k+out[i+j]*(1-k)
   }
 }
 drawPano=()=>{
   const scale=Math.min(1.35,Math.sqrt((gesture?172800:1840000)/(screenW*screenH)))
   const w=Math.round(screenW*scale),h=Math.round(screenH*scale)
   if(canvas.width!==w ||canvas.height!==h){canvas.width=w;canvas.height=h}
   const im=ctx.createImageData(w,h),out=im.data,mat=projection()
   const r=pose.yaw*RAD, u=Math.sin(r),v=Math.cos(r)
   const b=pose.pitch*RAD-(insert?Math.atan(36*pose.insert.shift/pose.insert.lens):0)
   const s=Math.sin(b),c=Math.cos(b),delta=2*span/w
   for(let y=0,i=0;y<h;y++){
     const dy=(h*.5-y-.5)*delta
     let x0=mat[6]+dy*mat[3]-mat[0]*(span-.5*delta)
     let y0=mat[7]+dy*mat[4]-mat[1]*(span-.5*delta)
     let z0=mat[8]+dy*mat[5]
     for(let x=0;x<w;x++,i+=4,x0+=delta*mat[0],y0+=delta*mat[1]){
       let strength=0,tu=0,tv=0
       if(film){
         const sc=u*x0+v*y0,z=c*sc+s*z0
         if(z>0){
           const rate=pose.insert.lens/(36*z)
           tu=.5+(v*x0-u*y0)*rate
           tv=.5-((-s*sc+c*z0)*rate-pose.insert.shift)/pose.insert.h
           strength=clamp(Math.min(tu,1-tu,tv,1-tv)*8,0,1)
           strength*=strength*(3-2*strength)
         }
       }
       if(strength<1)put(out,i,base,.5+Math.atan2(x0,y0)/(2*Math.PI),.5-Math.atan2(z0,Math.sqrt(x0*x0+y0*y0))/Math.PI,1)
       if(strength>0)put(out,i,film,tu,tv,strength)
       out[i+3]=255
     }
   }
   ctx.putImageData(im,0,0)
 }
}
function flash(t) {
 $('feedback').textContent=t;$('feedback').hidden=false
 clearTimeout(feedbackTime);feedbackTime=setTimeout(()=>$('feedback').hidden=true,2300)
}
function layout(){
 screenW=Math.max(1,canvas.clientWidth);screenH=Math.max(1,canvas.clientHeight)
 const limit=1.39*Math.min(1,screenW/screenH)
 span=clamp(Math.tan(pose.angle*.5*RAD)*zoom*Math.min(1.31,Math.max(.68,screenW/(1.625*screenH))),.168*Math.min(1,screenW/screenH),limit)
}
function refresh(){
 if(!raf)raf=requestAnimationFrame(()=>{
   raf=0
   if(!ready)return
   layout();drawPano()
   if(hearing)bearings()
   $('needle').setAttribute('transform','rotate('+(14-az)+' 30 30)')
   if(guide.open)orientMap()
   plotJumps()
 })
}
function stopHint(){shouldNudge=false;clearTimeout(timer);$('hint').hidden=true}
function restore(){
 az=pose.yaw;el=pose.pitch;zoom=1
 refresh()
}
function picture(name){
 const im=new Image()
 im.src='data:image/webp;base64,'+$(name).textContent.trim()
 return im.decode().then(()=>im)
}
async function go(id,route=true){
 const dst=place(id)
 if(!dst)return
 if(guide.open)guide.close()
 if(about.open)about.close()
 requested=dst
 const token=++loading
 if(ready)stopHint()
 if(ready && pose===dst){frame.classList.remove('switching');restore();return}
 frame.classList.add('switching')
 try{
    const [sky,detail]=await Promise.all([picture('view-'+id),dst.insert?picture('centre-'+id):Promise.resolve(null)])
    if(token!==loading)return
    front=sky;insert=detail;pose=dst
    prepare()
    $('title').textContent=pose.name;$('name').textContent=pose.title;$('note').textContent=pose.note
    document.title=pose.name+' · 雨后的爱丁堡'
    const j=places.indexOf(pose)
    $('index').textContent=pad(j+1)
    $('total').textContent=pad(places.length)
    $('before').title='上一站 · '+relative(-1).title
    $('after').title='下一站 · '+relative(1).title
    $('context').textContent=pose.title+'的取景位置在工程第 '+pose.frame+' 帧。'+pose.note
    ready=true
    if(route)try{history.replaceState(null,'','#'+id)}catch{}
    makeJumps()
    restore()
    frame.classList.remove('switching')
    $('loading').classList.add('done')
    if(shouldNudge){
       $('hint').hidden=false
       if(matchMedia('(pointer:coarse)').matches)$('hint').lastElementChild.textContent='拖动环视，双指缩放'
       timer=setTimeout(stopHint,4100)
    }
 }catch(err){
    if(token!==loading)return
    requested=pose
    console.error(err)
    if(!ready)$('loading').lastElementChild.textContent='全景载入失败。请在浏览器中打开完整文件。'
    else flash('未能载入这处全景，请重试')
    frame.classList.remove('switching')
 }
}
function relative(delta){return places[(places.indexOf(pose)+places.length+delta)%places.length]}
function shift(delta){go(places[(places.indexOf(requested||pose)+places.length+delta)%places.length].id)}
function makeJumps(){
 $('hotspots').replaceChildren()
 for(const t of pose.links){
    const next=place(t),a=next.position,b=pose.position
    let angle=Math.atan2(a[0]-b[0],a[1]-b[1])
    const button=document.createElement('button')
    button.className='jump'
    button.innerHTML='<svg><use href="#jump"/></svg><span></span>'
    button.lastElementChild.textContent=next.title
    button.setAttribute('aria-label','前往'+next.title);button.dataset.angle=angle
    button.onclick=()=>go(t)
    $('hotspots').appendChild(button)
 }
}
function plotJumps(){
 let used=[]
 for(const button of $('hotspots').children){
   const delta=+button.dataset.angle-az*RAD
   const yaw=Math.atan2(Math.sin(delta),Math.cos(delta))
   const x=(.5+.5*Math.tan(yaw)/span)*screenW
   let y=screenH*(screenW<=690?.555:.635)
   if(Math.abs(yaw)>1.5 || x<46 || x>screenW-88 || Math.abs(el)>52){button.hidden=true;continue}
   while(used.some(t=>Math.abs(t.x-x)<56&&Math.abs(t.y-y)<56))y-=58
   button.style.left=x+'px';button.style.top=y+'px'
   button.hidden=false
   button.firstChild.style.transform='rotate('+(yaw/RAD*.6)+'deg)'
   used.push({x,y})
 }
}
function dragging(on){
 gesture=on;frame.classList.toggle('panning',on)
 clearTimeout(settleTime)
 if(!on)refresh()
}
const fingers=new Map()
let lastGap=0,travelled=0
function gap(){
 let [a,b]=[...fingers.values()]
 return Math.hypot(a.x-b.x,a.y-b.y)
}
canvas.addEventListener('pointerdown',e=>{
 if(e.pointerType==='mouse' && e.button!==0)return
 stopHint();canvas.setPointerCapture(e.pointerId)
 fingers.set(e.pointerId,{x:e.clientX,y:e.clientY})
 if(fingers.size===1){travelled=0}
 if(fingers.size===2)lastGap=gap()
 dragging(true)
})
canvas.addEventListener('pointermove',e=>{
 if(!fingers.has(e.pointerId))return
 const last=fingers.get(e.pointerId)
 let dx=e.clientX-last.x,dy=e.clientY-last.y
 travelled+=Math.abs(dx)+Math.abs(dy)
 fingers.set(e.pointerId,{x:e.clientX,y:e.clientY})
 if(fingers.size===1){
   const rate=2*span/(screenW*RAD)
   az-=dx*rate;el=clamp(el+dy*rate,-87.,87.)
 }else if(fingers.size===2){
   const dist=gap();zoom=clamp(zoom*lastGap/Math.max(dist,5),.27,2.4);lastGap=dist
 }
 refresh()
})
function drop(e){
 if(!fingers.delete(e.pointerId))return
 if(!fingers.size){
    dragging(false)
    if(travelled<3&&e.type==='pointerup'&&frame.classList.contains('bare'))clean(false)
 }
}
for(const t of ['pointercancel','pointerup','lostpointercapture'])canvas.addEventListener(t,drop)
function scale(ratio){
 const old=span
 zoom=clamp(zoom*ratio,.22,3.7);layout()
 if(Math.abs(old-span)<.0001 && (ratio>1||ratio<1))zoom/=ratio
 refresh()
}
canvas.addEventListener('wheel',e=>{
 e.preventDefault();stopHint();dragging(true)
 scale(Math.exp(clamp(e.deltaY,-120,120)*.0024))
 settleTime=setTimeout(()=>{if(!fingers.size)dragging(false)},120)
},{passive:false})
canvas.addEventListener('dblclick',()=>{restore();stopHint()})
function clean(value){
 frame.classList.toggle('bare',value)
 $('reveal').tabIndex=value?0:-1
 stopHint()
}
$('before').onclick=()=>shift(-1)
$('after').onclick=()=>shift(1)
$('brand').onclick=()=>go(1)
$('compass').onclick=restore
$('zoomout').onclick=()=>scale(1.23)
$('zoomin').onclick=()=>scale(.81)
$('vanish').onclick=()=>clean(true)
$('reveal').onclick=()=>clean(false)
$('reveal').tabIndex=-1
$('tips').onclick=()=>{stopHint();about.showModal()}
for(let d of [guide,about]){
 d.querySelector('button.dismiss').onclick=()=>d.close()
 d.addEventListener('click',e=>{
   if(e.target!==d)return
   const q=d.getBoundingClientRect()
   if(e.clientX<q.x||e.clientX>q.right||e.clientY<q.y||e.clientY>q.bottom)d.close()
 })
}
$('expand').hidden=!document.fullscreenEnabled
$('expand').onclick=async()=>{
 try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}
 catch{flash('当前浏览器不支持全屏')}
}
document.addEventListener('fullscreenchange',()=>{
 const v=!!document.fullscreenElement
 changeIcon($('expand'),v?'shrink':'full')
 setLabel($('expand'),v?'退出全屏':'全屏')
 refresh()
})
/* LISTEN */
const svgNS='http://www.w3.org/2000/svg'
function component(parent,key,attrs,text){
 const g=document.createElementNS(svgNS,key)
 for(const name in attrs)g.setAttribute(name,attrs[name])
 if(text)g.textContent=text
 parent.appendChild(g)
 return g
}
function drawing(lines,fill,stroke,width,alpha=1){
 const d=lines.map(p=>'M'+p.map(([x,y])=>x+' '+(-y)).join('L')+(fill==='none'?'':'Z')).join('')
 return component(plan,'path',{d,fill,stroke,'stroke-width':width,'stroke-linejoin':'round','stroke-linecap':'round',opacity:alpha})
}
function label(x,y,t,angle=0,sz=10,fill='#38525b'){
 component(plan,'text',{transform:'translate('+x+' '+y+') rotate('+angle+')',fill,'font-family':'Exchange,Georgia,serif','font-size':sz,'text-anchor':'middle',stroke:'#eef3f1','stroke-width':2,'stroke-opacity':'.82','paint-order':'stroke'},t)
}
const callouts={3:[-12,-7],4:[-12,-1],16:[-11,5],5:[-8,8],6:[9,-5],8:[-4,-5],9:[5,5],11:[11,5],14:[-5,5],23:[-2,-6],28:[5,-2],29:[-4,3],30:[7,2],31:[-4,3],32:[-4,-6],35:[-4,-4],36:[4,1],40:[-7,4],46:[-9,9],47:[0,-14]}
const inks=['#164d58','#943e46','#98651c','#164d58','#a13845','#9b641b','#514b86','#164d58']
const names=['桥与高街','两条石巷','车站与肉市巷','下坡','上露台','作家庭院','银行','城门']
const sheets=[
 {box:[-169,-230,386,421],routes:[0,1,2],inside:i=>i<=23},
 {box:[-316,16,273,295],routes:[3,4,5,6],inside:i=>i===12||(i>=24&&i<=40)},
 {box:[-558,-34,378,411],routes:[7],inside:i=>i===33||i>=40}
]
const sheetOf=id=>id<24?0:id<40?1:2
for(const a of $('sheets').children)a.onclick=()=>createPlan(+a.dataset.sheet)

let cone
function orientMap(){
 if(!cone)return
 const [x,y]=pose.position
 cone.setAttribute('transform','translate('+x+' '+(-y)+') rotate('+az+')')
}
function locate(p){
 $('mapnum').textContent=pad(places.indexOf(p)+1)
 $('mapname').textContent=p.title
 $('mapdetail').textContent=p.name+'  ·  第 '+p.frame+' 帧'
 $('altitude').textContent=(p.position[2]+60).toFixed(1)+' m'
}
function createPlan(n=sheetOf(pose.id)){
 const sheet=sheets[n]
 const {box,routes,inside}=sheet
 const [left,top,width,height]=box
 const k=width/386
 plan.setAttribute('viewBox',box.join(' '))
 for(const a of $('sheets').children){
  a.setAttribute('aria-pressed',+a.dataset.sheet===n)
  a.toggleAttribute('data-here',+a.dataset.sheet===sheetOf(pose.id))
  a.disabled=!places.some(p=>sheets[+a.dataset.sheet].inside(p.id))
 }
 $('legend').replaceChildren(...routes.map(i=>{
   const legend=document.createElement('span')
   legend.textContent='ABCEFGHI'[i]+'  '+names[i]
   legend.style.setProperty('--swatch',inks[i]);return legend
 }))
 plan.replaceChildren()
 const g=cartography
 drawing(g.park,'#c6d6c8','#b3c5bf',.42)
 drawing(g.terrain,'none','#829d92',.66,.43)
 drawing(g.other,'none','#fcfcfa',4.7)
 drawing(g.paths,'none','#fffefa',1.25)
 drawing(g.steps,'none','#c0a787',1.6).setAttribute('stroke-dasharray','0.7,1.15')
 for(const [x,y,r] of g.trees)component(plan,'circle',{cx:x,cy:-y,r,fill:'#adbfaf',stroke:'#c9d9cd','stroke-width':.34})
 drawing(g.blocks,'#b9c5c8','#eff2f1',.7)
 drawing(g.station,'#d9e1e2','#b6c6c9',.8)
 drawing(g.tracks,'none','#97aaae',.55,.94)
 drawing(g.roads,'none','#ffffff',8.5)
 drawing([g.roads[3],g.roads[5]],'none','#fff',15.6)
 for(const i of routes){
   drawing([g.main[i]],'none','#fff',4.6*k)
   drawing([g.main[i]],'none',inks[i],2.78*k)
 }
 if(n===0){
 label(-82,-207,'Princes Street',-2,11.5)
 label(-92,-145,'Princes St Gardens',-3,10,'#376450')
 label(97,-104,'Waverley Station',-7,13)
 label(17,-93,'Waverley Bridge',-90,11.7)
 label(101,18,'Market Street',0,11.1)
 label(75,38,'Cockburn Street',10,10.8)
 label(194,-64,'North Bridge',-90,11)
 label(89,161,'High Street',3,10.6)
 label(-11,163,'St Giles’',-6,11.7)
 label(-90,113,'Old Town',-4.4,14)
 }else if(n===1){
   label(-218,57,'North Bank St',-4,8.5)
   label(-94,65,'The Mound',9,8.7)
   label(-204,88,'Makars’ Court',-7,8.8)
   label(-195,126,'Lawnmarket',-4,8.4)
   label(-98,209,'George IV Bridge',90,8.4)
   label(-222,220,'Victoria Street',-12,8.4)
   label(-258,247,'West Bow',65,8.7)
   label(-203,275,'Cowgate',-6,8.6)
   label(-275,132,'The Hub',0,9.1)
 }else{
   label(-373,63,'Princes Street Gardens',-4,13,'#376450')
   label(-371,101,'Ramsay Garden',-4,10.8)
   label(-435,169,'Esplanade',-2.3,11.2)
   label(-318,125,'Castlehill',-3,10.2)
   label(-270,184,'The Hub',-2,12)
   label(-386,217,'Johnston Terrace',-8,12.4)
   label(-366,285,'Grassmarket',-11,14.2)
   label(-499,89,'Castle Rock',-6,12.6)
 }
 const north=component(plan,'g',{transform:`translate(${left+25*k},${top+36*k}) scale(${k}) rotate(14)`})
 component(north,'path',{d:'M0 -13 L-5 7 L0 3 L5 7Z',fill:'#164d58',stroke:'#164d58','stroke-width':.8})
 component(north,'path',{d:'M0 -12V2.6L4.5 6Z',fill:'#edf1ef'})
 component(north,'text',{x:0,y:-17,fill:'#164d58','font-size':10,'text-anchor':'middle','font-weight':600},'N')
 const rule=component(plan,'g',{transform:`translate(${left+16*k} ${top+height-15*k})`})
 component(rule,'path',{d:'M0 -4V0H50V-4M25 0V-4',fill:'none',stroke:'#14262c','stroke-width':1.34})
 label(left+16*k+25,top+height-23*k,'50 m',0,10.1*k)
 cone=component(plan,'g',{visibility:inside(pose.id)?'visible':'hidden'})
 component(cone,'path',{d:'M0 0L-16 -29A33 33 0 0 1 16 -29Z',fill:'#d89936',opacity:.51})
 orientMap()
 for(const p of places){
   if(!inside(p.id))continue
   const [u,v]=p.position
   const [dx,dy]=callouts[p.id]||[0,0]
   const x=u+dx,y=-v+dy
   if(dx||dy){
     component(plan,'line',{x1:u,y1:-v,x2:x,y2:y,stroke:'#294951','stroke-width':1.36})
     component(plan,'circle',{cx:u,cy:-v,r:1.89,fill:'#294951'})
   }
   const pin=component(plan,'g',{class:'pin'+(p===pose?' active':''),transform:'translate('+x+' '+y+') scale('+k+')',
      role:'button',tabindex:0,'aria-label':'第 '+p.id+' 站 '+p.title})
   component(pin,'title',{},p.title+' · '+p.name)
   component(pin,'circle',{r:p===pose?10.8:9.44})
   component(pin,'text',{x:0,y:3.08},pad(places.indexOf(p)+1))
   pin.onclick=()=>go(p.id)
   pin.onpointerenter=pin.onfocus=()=>locate(p)
   pin.onpointerleave=pin.onblur=()=>locate(pose)
   pin.onkeydown=e=>{if([' ','Enter'].includes(e.key)){e.preventDefault();go(p.id)}}
 }
 locate(pose)
}
function createList(){
 const box=$('list')
 box.replaceChildren()
 for(const [i,p] of places.entries()){
    const a=document.createElement('button')
    a.innerHTML='<b></b><span></span><em></em>'
    a.firstChild.textContent=pad(i+1)
    a.children[1].textContent=p.title
    const name=document.createElement('small')
    name.textContent=p.name;a.children[1].appendChild(name)
    a.lastChild.textContent=p===pose?'当前位置':allZones[p.zone]
    if(p===pose)a.setAttribute('aria-current','location')
    a.onclick=()=>go(p.id)
    box.appendChild(a)
 }
}
function page(index){
 const isMap=index==='map'
 $('maptab').setAttribute('aria-pressed',isMap)
 $('listtab').setAttribute('aria-pressed',!isMap)
 $('cartography').hidden=!isMap;$('list').hidden=isMap
 if(!isMap)requestAnimationFrame(()=>$('list').querySelector('[aria-current]')?.scrollIntoView({block:'center'}))
}
function openMap(index){
 stopHint()
 if(guide.open){guide.close();return}
 createPlan();createList();page(index)
 guide.showModal()
}
$('openmap').onclick=()=>openMap('map')
$('count').onclick=()=>openMap('list')
$('maptab').onclick=()=>page('map')
$('listtab').onclick=()=>page('list')
window.addEventListener('keydown',e=>{
 if(e.altKey||e.metaKey||e.ctrlKey)return
 const k=e.key.toLowerCase()
 if(about.open)return
 if(guide.open){if(k==='m')guide.close();return}
 if(['arrowleft','arrowright','w','a','s','d','m','+','=','-','home','h'].includes(k))stopHint()
 else if(k==='escape')clean(false)
 else return
 e.preventDefault()
 if(k==='arrowleft')shift(-1)
 if(k==='arrowright')shift(1)
 if(k==='m')openMap('map')
 if(k==='home')restore()
 if(k==='h')clean(!frame.classList.contains('bare'))
 if(k==='+'||k==='=')scale(.81)
 if(k==='-')scale(1.23)
 if(k==='a')az-=5
 if(k==='d')az+=5
 if(k==='w')el=clamp(el+5,-87,87)
 if(k==='s')el=clamp(el-5,-87,87)
 refresh()
})
window.addEventListener('resize',refresh)
window.addEventListener('hashchange',()=>go(place(location.hash.slice(1))?.id||1,false))
if(gl){
 renderGL()
 canvas.addEventListener('webglcontextlost',e=>e.preventDefault())
 canvas.addEventListener('webglcontextrestored',()=>{renderGL();prepare();refresh()})
}else renderSoftware()
go(place(location.hash.slice(1))?.id||1,false)
