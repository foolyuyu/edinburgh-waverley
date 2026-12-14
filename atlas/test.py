"""Exercise a generated, offline HTML file in an isolated headless browser."""
from pathlib import Path
import sys,time,os,json
from playwright.sync_api import sync_playwright,expect
source=Path(sys.argv[1]).resolve()
shots=Path(sys.argv[2]).resolve();shots.mkdir(exist_ok=True,parents=True)
def check(b,mode):
    ctx=b.new_context(viewport={'width':1440,'height':888},device_scale_factor=1,offline=True)
    p=ctx.new_page()
    errors=[]
    p.on('pageerror',lambda error:errors.append(str(error)))
    p.on('request',lambda r:errors.append('Unexpected network request: '+r.url)if r.url.startswith(('https','http:')) else None)
    p.on('console',lambda m:print('Page error:',m.text[:250],flush=True) if m.type=='error'else None)
    def snap(name):
        p.wait_for_timeout(495)
        p.screenshot(path=shots/(mode+'-'+name+'.jpg'),type='jpeg',quality=92,timeout=20000)
    p.set_default_timeout(20000)
    try:
        p.goto(source.as_uri(),wait_until='networkidle',timeout=100000)
        p.wait_for_selector('#loading.done',state='attached',timeout=35000)
        print('Renderer:',p.evaluate('gl?"webgl2":"canvas"'),flush=True)
        expect(p.locator('#title')).to_have_text('Waverley Bridge')
        p.keyboard.press('Home')
        snap('initial')
        p.mouse.move(740,350);p.mouse.down();p.mouse.move(908,356,steps=7);p.mouse.up()
        p.mouse.wheel(0,-76);p.wait_for_timeout(410)
        assert abs(p.evaluate('az')-179.9)>4
        assert p.evaluate('zoom')<1.
        p.locator('#compass').click()
        assert abs(p.evaluate('az')-179.9)<1
        p.locator('#openmap').click()
        snap('map')
        n=p.evaluate('places.length')
        assert p.locator('.pin').count()==p.evaluate('places.filter(x=>sheets[0].inside(x.id)).length')
        if n>23:
            for i in (1,2,0):
                p.locator(f'[data-sheet="{i}"]').click()
                expected=p.evaluate(f'places.filter(x=>sheets[{i}].inside(x.id)).length')
                assert expected==p.locator('.pin').count()>0
                assert p.locator('.pin').evaluate_all('''pins=>{
                  const map=document.querySelector('#plan').getBoundingClientRect()
                  const boxes=pins.map(x=>x.getBoundingClientRect())
                  return boxes.every((b,j)=>b.left>=map.left&&b.top>=map.top&&b.right<=map.right&&b.bottom<=map.bottom&&
                     boxes.every((q,k)=>j===k||Math.hypot(q.x+q.width/2-b.x-b.width/2,q.y+q.height/2-b.y-b.height/2)>(b.width+q.width)*.46))
                }'''),i
                snap('map-'+str(i))
        p.locator('.pin[aria-label*="内院"]').click()
        expect(p.locator('#title')).to_have_text('The Royal Exchange')
        p.wait_for_selector('#viewer:not(.switching)')
        snap('hall')
        p.keyboard.press('ArrowLeft')
        expect(p.locator('#title')).to_have_text('Above the Old Town')
        p.locator('#count').click()
        expect(p.locator('#list')).to_be_visible()
        p.locator('#list button').filter(has_text='沃里斯顿巷口').click()
        expect(p.locator('#title')).to_have_text('Warriston’s Close')
        p.keyboard.press('h')
        expect(p.locator('#caption')).to_be_hidden()
        p.locator('#reveal').click()
        expect(p.locator('#caption')).to_be_visible()
        p.locator('#tips').click()
        expect(p.locator('#about')).to_be_visible()
        p.keyboard.press('Escape')
        if not p.locator('#audio').is_hidden():
            p.locator('#audio').click()
            p.wait_for_function('hearing===true')
            print('Audio:',p.evaluate('plain?"base layer":Object.keys(sources).join(",")'),flush=True)
            if not p.evaluate('plain'):
                assert p.evaluate('bus.state==="running"&&Object.keys(sources).length===5')
                p.wait_for_function('sources.court.power.gain.value > .45 && sources.station.power.gain.value < .2')
                gains=p.evaluate('[sources.station.power.gain.value,sources.court.power.gain.value]')
                p.locator('#brand').click()
                expect(p.locator('#title')).to_have_text('Waverley Bridge')
                print('After power-up',gains,flush=True)
                p.wait_for_function('pose.id===1 && sources.court.power.gain.value < .275 && sources.station.power.gain.value > .55')
                print('Station 01',p.evaluate('[sources.station.power.gain.value,sources.court.power.gain.value]'),flush=True)
                assert p.evaluate('sources.station.power.gain.value')>gains[0]+.15
                assert p.evaluate('sources.court.power.gain.value')<gains[1]-.065
                p.locator('#count').click()
                p.locator('#list button').filter(has_text='沃里斯顿巷口').click()
                expect(p.locator('#title')).to_have_text('Warriston’s Close')
            p.locator('#audio').click()
            p.wait_for_function('!hearing && (plain?sound.paused:bus.state==="suspended")')
        p.set_viewport_size({'width':390,'height':844})
        snap('phone')
        p.keyboard.press('m');snap('phone-map')
        if n>23:
            p.locator('[data-sheet="1"]').click();snap('phone-middle')
            p.locator('.pin[aria-label*="维多利亚露台"]').click()
            expect(p.locator('#title')).to_have_text('Victoria Terrace')
            snap('terrace')
            p.keyboard.press('m')
            assert p.locator('[data-sheet="1"]').get_attribute('aria-pressed')=='true'
            p.locator('[data-sheet="2"]').click();snap('phone-west')
            p.locator('.pin[aria-label*="门洞里"]').click()
            expect(p.locator('#title')).to_have_text('Within the gateway');snap('gate')
            p.keyboard.press('m')
            assert p.locator('[data-sheet="2"]').get_attribute('aria-pressed')=='true'
        p.keyboard.press('Escape')
        p.locator('#brand').click()
        expect(p.locator('#title')).to_have_text('Waverley Bridge')
        snap('mobile')
        if n>=23:
            p.locator('.jump[aria-label="前往车站南口"]').click()
            expect(p.locator('#name')).to_have_text('车站南口')
            p.locator('#before').click()
            expect(p.locator('#title')).to_have_text('Waverley Bridge')
        if mode=='normal' and n>=23:
            for idx in range(2,n+1):
                p.keyboard.press('ArrowRight')
                expect(p.locator('#index')).to_have_text('%02d'%idx)
                p.wait_for_timeout(143)
                assert p.evaluate("document.querySelector('h1').getBoundingClientRect().right <= innerWidth"),idx
            p.keyboard.press('ArrowRight')
            expect(p.locator('#index')).to_have_text('01')
        assert not errors,errors
        print('PASS',mode,flush=True)
    except Exception:
        print('FAIL',errors,flush=True)
        print(p.evaluate('JSON.stringify([pose?.id,hearing,bus?.state,bus?.currentTime,sources.station?.power.gain.value,sources.court?.power.gain.value])'),flush=True)
        snap('error')
        raise
    finally:ctx.close()
with sync_playwright() as pw:
    for mode in ('normal','fallback'):
        opt=dict(headless=True,args=['--enable-unsafe-swiftshader'] if mode=='normal' else ['--disable-webgl'])
        if os.getenv('WV_TEST_BROWSER'):opt['executable_path']=os.environ['WV_TEST_BROWSER']
        browser=pw.chromium.launch(**opt)
        try:check(browser,mode)
        finally:browser.close()
