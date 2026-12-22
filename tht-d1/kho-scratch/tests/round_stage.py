"""Kiểm thao tác thật trên sân khấu Scratch GUI trong Chromium."""
import json

def check_round(page,folder,out,load,start,hit,status,canvas,wanted):
    cases=json.loads((folder/'round.json').read_text())
    page.evaluate("""()=>{window.said=[];vm.runtime.on('SAY',(t,k,s)=>{if(s)window.said.push(s)})}""")
    for case in cases:
        code=case['id']
        if wanted and code not in wanted: continue
        load(folder/(code+'-2-hoan-chinh.sb3'))
        mode=case['mode']
        def snap(label):
            page.screenshot(path=out/(code+'-'+label+'.jpg'),clip=canvas,quality=85)
        def wait_done():
            page.wait_for_function("()=>!vm.runtime.threads.some(t=>!t.updateMonitor)",timeout=17000)
        def pointer(x,y):
            page.mouse.move(canvas['x']+(240+x)*canvas['width']/480,canvas['y']+(180-y)*canvas['height']/360)
        start()
        initial=status()
        if mode=='sensor':
            pointer(-120,-80)
            wait_done()
        elif mode=='cards':
            if code in ['S353','S357']:page.wait_for_timeout(1900)
            hit(-82,-122,False,160)
            wait_done()
        else:hit(201,140,False,180)
        wrong=status()
        start()
        reset=status()
        if mode!='sensor':snap('start')
        if mode=='sensor':
            pointer(100,60)
            page.mouse.down()
            snap('start')
            page.wait_for_timeout(1630)
        else:
            if code in ['S353','S357']:page.wait_for_timeout(1900)
            _,x,y,_=reset[0][1+case['target']]
            hit(x,y,True,80)
        snap('mid')
        try:wait_done()
        except Exception: print('TIMEOUT',code,flush=True)
        if mode=='sensor':page.mouse.up()
        page.wait_for_timeout(100)
        result=status()
        snap('end')
        (out/(code+'.json')).write_text(json.dumps([initial,wrong,reset,result],ensure_ascii=False))
        print(code,mode,result[0][1],result[1],result[2][-1:],flush=True)
