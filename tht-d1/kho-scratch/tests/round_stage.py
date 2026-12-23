"""Kiểm thao tác thật trên sân khấu Scratch GUI trong Chromium."""
import json, os

def check_round(page,folder,out,load,start,hit,status,canvas,wanted):
    cases=json.loads((folder/'round.json').read_text())
    page.evaluate("""()=>{window.said=[];vm.runtime.on('SAY',(t,k,s)=>{if(s)window.said.push(s)})}""")
    failures=[]
    for case in cases:
        code=case['id']
        if wanted and code not in wanted: continue
        if os.getenv('STUDENT'):
            from student_blocks import assemble
            load(folder/(code+'-1-canh-mau.sb3'))
            assemble(page,code)
            page.screenshot(path=out/(code+'-blocks.jpg'),quality=85)
        else:
            load(folder/(code+'-2-hoan-chinh.sb3'))
        mode=case['mode']
        def snap(label):
            page.screenshot(path=out/(code+'-'+label+'.jpg'),clip=canvas,quality=85)
        def wait_done():
            page.wait_for_function("()=>!vm.runtime.threads.some(t=>!t.updateMonitor)",timeout=17000)
        def pointer(x,y):
            page.mouse.move(canvas['x']+(240+x)*canvas['width']/480,canvas['y']+(180-y)*canvas['height']/360)
        if mode=='cards':
            start()
            if code in ['S353','S357']: page.wait_for_timeout(1900)
            startCards=status()[0]
            _,x,y,_=startCards[case['target']]
            _,x2,y2,_=startCards[case['target']+1]
            hit(x,y,False,45)
            hit(x2,y2,False,45)
            hit(x2,y2,False,45)
            wait_done()
            rapid=status()
            (out/(code+'-rapid.json')).write_text(json.dumps(rapid,ensure_ascii=False))
        start()
        initial=status()
        if mode=='sensor':
            pointer(-120,-80)
            wait_done()
        elif mode=='cards':
            if code in ['S353','S357']:page.wait_for_timeout(1900)
            _,wx,wy,_=initial[0][case['target']]
            hit(wx,wy,False,160)
            wait_done()
        elif case.get('wrong') is not None:
            _,wx,wy,_=initial[0][case['wrong']+1]
            hit(wx,wy,False,160)
            wait_done()
        else:hit(201,140,False,180)
        wrong=status()
        if mode=='cards':
            snap('other')
            expected=case.get('alternatives',{})
            if case.get('lock') and (rapid[0][1][3]!=wrong[0][1][3] or any(str(rapid[1][k])!=str(v) for k,v in wrong[1].items() if k!='Thời gian')):
                failures.append(code+' chọn liên tiếp')
            if code=='S260':
                assert [r[3] for r in wrong[0]]==[0,0,0,0,1,0] and wrong[1]['Khóa']=='1',wrong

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
        for actor in case.get('actions',[])[1:]:
            wait_done()
            _,x,y,_=status()[0][1+actor]
            hit(x,y,True,160)
        for _ in range(case.get('taps',1)-1):
            _,x,y,_=status()[0][1+case['target']]
            hit(x,y,True,170)
        try:wait_done()
        except Exception as error: raise RuntimeError(code) from error
        if mode=='sensor':page.mouse.up()
        page.wait_for_timeout(100)
        result=status()
        snap('end')
        (out/(code+'.json')).write_text(json.dumps([initial,wrong,reset,result],ensure_ascii=False))
        try:
            verify_round(case, [initial, wrong, reset, result])
            if mode=='cards' and not case.get('lock'):
                verify_round(case, [initial, wrong, reset, rapid])
            if code=='S260': assert [r[3] for r in result[0]]==[1,1,0,0,1,1]
        except AssertionError as err:
            failures.append(code)
            print('FAIL',code,err,flush=True)
        print(code,mode,result[0][1],result[1],result[2][-1:],flush=True)


    assert not failures,failures

def verify_round(case, states):
    """So các trạng thái nhìn thấy với kết quả của bài, độc lập với bộ chạy VM."""
    initial, wrong, reset, result = states
    code = case['id']
    assert initial[:2] == reset[:2], (code, 'đặt lại', initial, reset)
    if case['mode'] == 'click':
        assert initial[:2] == wrong[:2], (code, 'bấm nền', wrong)
    actors, variables, speech = result
    values = dict(variables, x=actors[1][1], y=actors[1][2], wear=actors[1][3]+1,
                  back=actors[0][3]+1, otherY=actors[2][2])
    for key, expected in case['tests'].items():
        if key == 'say':
            assert str(expected).replace('_', ' ') in map(str, speech), (code, speech)
        elif key in values and str(values[key]) != str(expected):
            assert abs(float(values[key])-float(expected)) < .1, (code, key, values[key], expected)
