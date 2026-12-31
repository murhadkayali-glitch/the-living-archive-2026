"""Run with Python, Playwright and Chromium. Set CHROMIUM to the executable path."""
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/tmp/chromium'),args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 for normal in (True,False):
  t=b.new_page(viewport={'width':360,'height':640})
  t.on('pageerror',lambda e:print('ERROR',e,e.stack[:300]))
  t.clock.install()
  t.add_init_script('window.requestAnimationFrame=f=>window.frame=f')
  if not normal:t.add_init_script("const old=HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext=function(n,...a){return n.includes('webgl')?null:old.call(this,n,...a)}")
  t.goto('file://'+os.path.abspath('index.html'))
  print('initial',t.evaluate("[stage,!!renderer]"))
  t.evaluate("""()=>{window.cl=(n)=>document.querySelector('#g'+n).click();window.openChallenge=n=>{stopGame();if(renderer){go(n);document.querySelector('#interact').click()}else document.querySelector('#rec'+n+' .challenge').click();if(!document.querySelector('#game4').open)throw Error('failed to open '+n)};openChallenge(1)}""")
  for i in range(4):
   t.evaluate("cl('Tap')");t.clock.fast_forward(210)
  t.clock.fast_forward(2200)
  for i in range(4):
   t.evaluate("cl('Tap')");t.clock.fast_forward(210)
  print(t.evaluate('[rhythm,results]'))
  t.evaluate("openChallenge(2);cl('Go')")
  for k in 'DJFK-KJDF-FDKJ-':
   if k!='-':t.keyboard.press(k.lower())
   t.clock.run_for(1001)
  print(t.evaluate('results'))
  print(t.evaluate("""()=>{openChallenge(3);document.querySelector('#gAngle').value=21;cl('Check');openChallenge(4);cl('Scan');cl('Scan');cl('Scan');cl(2);openChallenge(5);cl(1);cl(4);cl(3);openChallenge(6);[0,0,0,1,2,2].forEach(cl);cl(1);return [[...completed],[...visited],results,rhythm]}"""))
  t.evaluate("""()=>{if(renderer)go(7);else document.querySelector('#card').click()}""")
  print(t.evaluate("document.body.innerText.slice(-500)"))
  t.close()
 b.close()

from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/tmp/chromium'),args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 t=b.new_page(viewport={'width':360,'height':640})
 t.on('pageerror',lambda e:print('ERROR',e))
 t.add_init_script("window.requestAnimationFrame=f=>window.frame=f")
 t.goto('file://'+os.path.abspath('index.html'))
 print(t.evaluate("""()=>{paint=()=>{}; $('map').click();let n=menu.querySelectorAll('#floorplan button').length;$('replay').click();$('skip').click();step(last+500);let old=elapsed;world.dispatchEvent(new PointerEvent('pointerdown',{pointerId:0}));step(last+500);let hold=[paused,tour,old===elapsed];$('pause').click();let seq=[];for(let i=0;i<930;i++){step(last+100);if(stage!==seq.at(-1))seq.push(stage)}return [n,hold,seq,visited.size,completed.size,document.querySelector('#laFinal')?.open]}""".replace("world.dispatchEvent(new PointerEvent('pointerdown',{pointerId:0}))","manual()")))
 b.close()

from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/tmp/chromium'),args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 for gl in (True,False):
  t=b.new_page(viewport=dict(width=1152,height=648))
  errors=[]
  t.on('pageerror',lambda e:errors.append(str(e)))
  t.clock.install()
  t.add_init_script("window.requestAnimationFrame=f=>window.frame=f")
  if not gl:t.add_init_script("const old=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(n,...a){return n.includes('webgl')?null:old.call(this,n,...a)}")
  t.goto('file://'+os.path.abspath('index.html'))
  ev=t.evaluate
  assert ev('!!renderer')==gl
  ev("if(renderer){go(0);$('switch').click();seatFrame(5);viewSeat()}else $('quick6').click()")
  for i in range(6):
   assert ev("i=>{$('tongue').click();$('controls6').children[i].click();return part===i&&$('sr6').textContent.includes(journey[i][ar?1:0])}",i)
  t.keyboard.press('Escape')
  assert ev("!seat&&(renderer?stage===0:$('archive').open)")
  ev("if(renderer){go(7);showFinale()}else $('card').click();document.querySelector('.laRecord').click()")
  def taps(g):
   for j in range(4):
    t.keyboard.press('Space');t.clock.fast_forward(g)
  taps(210);t.clock.fast_forward(2200);taps(850)
  print(gl,ev("[completed.size,document.activeElement.id]"),errors)
  assert ev("!completed.size&&!!$('gRetry')")
  ev("$('gRetry').click()")
  taps(220);t.clock.fast_forward(2200);taps(220)
  print(ev("[document.activeElement.id,completed.size,rhythm,$('gNote').textContent]"),errors)
  ev("stopGame()")
  t.wait_for_selector('#laFinal[open]',state='attached',timeout=10000)
  print(ev("[$('laFinal')?.open,completed.size,rhythm]"),errors)
  assert ev("$('laFinal').open&&completed.size===1&&rhythm.length===4")
  ev("document.querySelector('.laClose').click();playGame(2);$('gGo').click()")
  t.keyboard.press('d');t.clock.run_for(15200)
  assert ev("!completed.has(2)&&!$('gGo').hidden")
  print('ok',errors)
  assert not errors
  t.close()
 b.close()

