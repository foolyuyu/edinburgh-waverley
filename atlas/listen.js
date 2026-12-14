// Five independently looping, local stereo recordings. Decode only on an explicit request.
const ear=$('audio')
const soundKeys=['sky','station','court','street','kirk']
let bus=null, plain=false, hearing=false, sources={}
const ambience={
 // open air, railway, roof drains, passers-by, high kirk, air cutoff
 bridge: [ .78,.69,.22,.73,.14,18500 ],
 station:[ .79,.84,.23,.47,.11,16700 ],
 town:   [ .56,.14,.58,.77,.27,9000  ],
 mile:   [ .85,.06,.22,.81,.73,16500 ],
 close:  [ .36,.08,.92,.26,.24,3350  ],
 crossing:[ .69,.07,.28,.77,.36,12600 ],
 bow:     [ .41,.02,.64,.83,.16, 7350 ],
 stair:   [ .29,.01,.95,.27,.13, 2460 ],
 terrace: [ .62,.02,.56,.57,.21,10980 ],
 court:   [ .37,.04,.77,.31,.24, 4220 ],
 ridge:   [ .74,.02,.28,.84,.34,15800 ],
 castle:  [ .96,.02,.07,.52,.12,18200 ],
 gate:    [ .52,.01,.34,.42,.11, 3520 ],
 high:   [ .79,.34,.04,.18,.42,11600 ]
}
function bearings(){
 if(!bus||!sources.sky)return
 const [x,y]=pose.position
 const levels=ambience[pose.zone].slice()
 if(pose.id===14){levels[5]=1640;levels[4]=.55;levels[3]=.4}
 if(pose.id===21){levels[1]=1;levels[3]=.23}
 if(pose.id===23){levels[3]=.37;levels[2]=.42;levels[5]=6500}
 if(pose.id===47){levels[1]=.06;levels[4]=.18}
 if(pose.id===19){levels[1]=.23;levels[4]=.08}
 const point=(a,b)=>Math.atan2(a-x,b-y)
 const bearings=[0,point(clamp(x+24,-65,133),87),pose.yaw*RAD+1.23,pose.yaw*RAD-.78,point(-9,-155)]
 for(let i=0;i<soundKeys.length;i++){
   const name=soundKeys[i], row=sources[name]
   if(!row)continue
   const heading=bearings[i]-az*RAD
   const far=i===1||i===4
   const intensity=levels[i]*(far?.88+.12*Math.cos(heading):1)
   const time=bus.currentTime
   row.power.gain.setTargetAtTime(intensity,time,.26)
   if(row.filter)row.filter.frequency.setTargetAtTime(far?levels[5]*.74:levels[5],time,.29)
   if(row.pan)row.pan.pan.setTargetAtTime(Math.sin(heading)*[0,.51,.24,.21,.48][i],time,.09)
 }
}
async function acousticScene(){
 const context=window.AudioContext||window.webkitAudioContext
 if(!context||!$('sound-station'))plain=true
 if(!plain&&!bus){
   try{
     bus=new context({sampleRate:32000})
     await bus.resume()
     const master=bus.createGain()
     master.gain.value=.56
     master.connect(bus.destination)
     for(const name of soundKeys){
       const bytes=atob(name==='sky'?sound.dataset.src.split(',')[1]:$('sound-'+name).textContent)
       const file=new Uint8Array(bytes.length)
       for(let i=0;i<file.length;i++)file[i]=bytes.charCodeAt(i)
       const src=bus.createBufferSource()
       src.buffer=await bus.decodeAudioData(file.buffer)
       src.loop=true
       const power=bus.createGain()
       power.gain.value=0
       src.connect(power)
       let node=power,filter=null,pan=null
       if(name!=='court'){
         filter=bus.createBiquadFilter()
         filter.type='lowpass'
         filter.Q.value=-3
         node.connect(filter)
         node=filter
       }
       if(name!=='sky'&&bus.createStereoPanner){
         pan=bus.createStereoPanner()
         node.connect(pan)
         node=pan
       }
       node.connect(master)
       sources[name]={src,power,filter,pan}
     }
     const start=bus.currentTime+.025
     for(const row of Object.values(sources))row.src.start(start)
   }catch{
     if(bus)await bus.close().catch(()=>{})
     bus=null;sources={};plain=true
   }
 }
 if(plain){
   if(!sound.src){sound.src=sound.dataset.src;sound.volume=.57}
   await sound.play()
 }else{
   if(bus.state!=='running')await bus.resume()
   bearings()
 }
}
ear.hidden=!sound.dataset.src
function soundState(on){
  hearing=on
  ear.setAttribute('aria-pressed',String(on))
  setLabel(ear,on?'关闭环境音':'开启环境音')
  changeIcon(ear,on?'sound':'mute')
}
soundState(false)
ear.onclick=async()=>{
 ear.disabled=true
 try{
   if(!hearing){
     await acousticScene()
     soundState(true)
     if(document.hidden){
        if(plain)sound.pause()
        else await bus.suspend()
        soundState(false)
     }
   }else{
     if(plain)sound.pause()
     else await bus.suspend()
     soundState(false)
   }
 }catch{soundState(false);flash('此浏览器未能播放环境音')}
 finally{ear.disabled=false}
}
document.addEventListener('visibilitychange',()=>{
 if(document.hidden&&hearing&&!ear.disabled)ear.click()
})
