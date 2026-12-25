module.exports=({V,E,L,G,A,M,X,abs,J,S,C,I,H,T,D,P,findPath})=>{
const bad=(s,p,w,kind='variable')=>({path:findPath(s,p),kind,wrong:w});
const and=(a,b)=>['và',a,b],not=a=>['not',a],or=(a,b)=>['hoặc',a,b],mod=(a,b)=>['mod',a,b];
const drag=(actor,from,to)=>({drag:[from,[(from[0]+to[0])/2,(from[1]+to[1])/2],to],startActor:actor});
return [
{
id:'S030',bg:'duong-pho',positions:[[-165,-45],[-170,-135],[110,-115]],sizes:[23,26,100],vars:['Bến cuối','Đã tới','Bận'],hiddenVars:['Bận'],lists:{Dãy:[]},visibleLists:{Dãy:[325,6,146,100]},
guide:'Bấm biển chọn bến cuối 1, 2 hoặc 3. Rô-bốt xuất phát xe từ x=-165; các bến cách nhau 100 bước. Xe chỉ tới bến đã chọn; nhật ký ghi số bến đã ghé. Chờ hết lượt rồi chọn lại.',
scripts:[
[2,['flag'],S('Bến cuối',1),S('Đã tới',0),S('Bận',0),['wear','Một'],['wipe','Dãy']],
[2,['click'],['if',E(V('Bận'),0),[S('Bến cuối',A(1,mod(V('Bến cuối'),3))),['nextCostume']]]],
[1,['click'],['if',E(V('Bận'),0),[S('Bận',1),['send','Đi'],S('Bận',0)]]],
[0,['receive','Đi'],['go',-165,-45],S('Đã tới',0),['wipe','Dãy'],['repeat',V('Bến cuối'),[C('Đã tới',1),['glide',.45,A(-165,X(100,V('Đã tới'))),-45],['push',V('Đã tới'),'Dãy']]],['say',J('Dừng bến ',V('Đã tới'))]]
],
gestures:[T([H(2),H(1),D(2)],{'Bến cuối':2,'Đã tới':2,x:35,list:'1,2',thirdWear:2}),T([H(1),D(1.1)],{'Bến cuối':1,'Đã tới':1,x:-65,list:'1'}),T([H(2),H(2),H(1),D(2.6)],{'Bến cuối':3,'Đã tới':3,x:135,list:'1,2,3'}),T([H(2),H(1),D(2),H(2),H(1),D(2.5)],{'Bến cuối':3,'Đã tới':3,list:'1,2,3'})],
bug:s=>bad(s,r=>r[0]==='repeat'&&r[1]?.[1]==='Bến cuối',['repeat',3,s[3][5][2]]),criteria:['Chọn được bến cuối trước lượt đi','Xe chạy từng chặng và ghi bến thật','Dừng tại bến đã chọn, lượt sau làm mới','Xe quá bến · luôn lặp 3','Thay số lần lặp bằng 3, không đọc Bến cuối.'],hint:'Bến xa:Thử khoảng cách 80 bước giữa các bến.'
},
{
id:'S031',bg:'bien-dao',positions:[[-150,-30],[170,-125],[0,50],[-150,-30],[150,-30]],sizes:[22,25,64,100,100],layers:[5,4,3,1,2],pen:true,vars:['Dài','Chặng 1','Chặng 2'],guide:'Kéo Phao tới điểm giữa mới. Giữ bến trái (-150,-30) và bến phải (150,-30). Bấm Cá để thuyền vẽ hai chặng qua chính tâm phao, cộng khoảng cách. Kéo tiếp và đo lại, đường cũ bị xóa.',
scripts:[
[2,['flag'],['go',0,50]],
[2,['click'],['until',not(['pressed']),[['goMouse','_mouse_']]],['send','Vẽ']],
[1,['click'],['send','Vẽ']],
[0,['flag'],['clear'],['up'],['go',-150,-30],S('Dài',0)],
[0,['receive','Vẽ'],['clear'],['up'],['go',-150,-30],['penColor','#157f8c'],['width',4],S('Chặng 1',['distance','Phao']),['down'],['goMouse','Phao'],S('Chặng 2',['distance','Bến phải']),['goMouse','Bến phải'],['up'],S('Dài',['round',A(V('Chặng 1'),V('Chặng 2'))]),['say',J('Hai chặng: ',V('Dài'))]]
],
gestures:[T([drag(2,[0,50],[0,-30]),D(.5)],{Dài:300,'Chặng 1':150,'Chặng 2':150,x:150,thirdY:-30,penLength:300}),T([H(1),D(.5)],{Dài:340,'Chặng 1':170,'Chặng 2':170,x:150,penLength:340}),T([drag(2,[0,50],[-60,90]),D(.5)],{Dài:392,'Chặng 1':150,x:150,thirdX:-60,thirdY:90}),T([drag(2,[0,50],[60,-30]),D(.5)],{Dài:300,'Chặng 1':210,'Chặng 2':90,penLength:300})],
bug:s=>bad(s,r=>r[0]==='goMouse'&&r[1]==='Phao',['go',0,50]),criteria:['Kéo phao, hai bến cố định','Đo hai đoạn bằng tọa độ thực và vẽ nối','Thay tuyến cũ bằng tuyến mới, tổng đúng','Gấp sai chỗ · luôn qua tọa độ cũ','Thay đi tới Phao bằng đi tới 0,50.'],hint:'Điểm thấp:Đặt phao dưới hai bến và so độ dài.',printCompact:true
},
{
id:'S032',bg:'ao-sen',positions:[[-150,-115],[170,-130],[-120,-10]],sizes:[24,25,78],layers:[4,2,1],vars:['Nhịp','Đoán','Hụt','Đang trôi','Nhảy'],hiddenVars:['Nhảy'],guide:'Cá thả Lá từ x=-120. Lá dịch 40 bước mỗi nhịp; bấm Ếch lúc đang trôi để nhảy đón vị trí của nhịp kế tiếp. So x Ếch với x Lá sau nhịp đó; bấm Cá đặt lại lượt.',
scripts:[
[1,['flag'],S('Nhịp',0),S('Đoán',0),S('Hụt',0),S('Đang trôi',0),S('Nhảy',0)],
[1,['click'],['if',E(V('Đang trôi'),0),[S('Đang trôi',1),S('Nhịp',0),S('Nhảy',0),S('Hụt',0),['send','Mới'],['send','Trôi'],S('Đang trôi',0)]]],
[2,['receive','Mới'],['go',-120,-10]],
[2,['receive','Trôi'],['repeat',5,[['wait',1.4],['dx',40],C('Nhịp',1),['if',E(V('Nhảy'),1),[S('Hụt',abs(M(['pos'],V('Đoán')))),S('Nhảy',2)]]]]],
[0,['receive','Mới'],['go',-150,-115]],
[0,['flag'],['go',-150,-115]],
[0,['click'],['if',and(E(V('Đang trôi'),1),E(V('Nhảy'),0)),[S('Đoán',A(['ofX','x position','Lá sen'],40)),S('Nhảy',1),['go',V('Đoán'),-10]]]]
],
gestures:[T([H(1),{waitVar:{Nhịp:1}},H(0),{waitVar:{Nhịp:2}},D(.2)],{Đoán:-40,Hụt:0,x:-40,thirdX:-40,Nhảy:2}),T([H(1),{waitVar:{Nhịp:2}},H(0),{waitVar:{Nhịp:3}},D(.2)],{Đoán:0,Hụt:0,x:0,thirdX:0}),T([H(0)],{'Đang trôi':0,Nhảy:0,x:-150}),T([H(1),{waitVar:{Nhịp:3}},H(0),D(3.5)],{Đoán:40,Hụt:0,x:40,thirdX:80,'Đang trôi':0})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Đoán'&&Array.isArray(r[2]),S('Đoán',['ofX','x position','Lá sen'])),criteria:['Lá trôi từng nhịp có tốc độ cố định','Dự đoán vị trí sau một nhịp, không dùng vị trí hiện tại','Đối chiếu sai lệch thật, chỉ nhận một lần nhảy','Ếch nhảy hụt · nhắm hiện tại','Bỏ cộng 40 ở tọa độ dự đoán.'],hint:'Lá nhanh:Đổi mỗi nhịp thành 50 và sửa dự đoán theo.'
},
{
id:'S040',bg:'ao-sen',positions:[[-170,-130],[170,-130],[-130,-25],[0,-25],[130,-25]],sizes:[25,25,86,86,86],vars:['Nhịp','Độ trễ','Bận','Đã qua'],hiddenVars:['Bận'],lists:{Dãy:[]},visibleLists:{Dãy:[330,6,145,99]},
guide:'Bấm Cá đổi nhịp 0,3 hoặc 0,6 giây. Ếch khởi sóng; Lá A nhô cao, sau một nhịp Lá B nhô, rồi Lá C. Mỗi lá trở về mặt ao sau một nhịp. Đợi đủ 3 lá, danh sách ghi thứ tự sóng đến.',
scripts:[
[0,['flag'],S('Nhịp',1),S('Độ trễ',.3),S('Bận',0),S('Đã qua',0),['wipe','Dãy']],
[1,['click'],['if',E(V('Bận'),0),[S('Nhịp',M(3,V('Nhịp'))),S('Độ trễ',X(V('Nhịp'),.3)),['say',J('Nhịp ',V('Độ trễ'))]]]],
[0,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Đã qua',0),['wipe','Dãy'],['send','Sóng'],S('Bận',0)]]],
[2,['receive','Sóng'],['sety',25],['push','A','Dãy'],C('Đã qua',1),['wait',V('Độ trễ')],['sety',-25]],
[3,['receive','Sóng'],['wait',V('Độ trễ')],['sety',25],['push','B','Dãy'],C('Đã qua',1),['wait',V('Độ trễ')],['sety',-25]],
[4,['receive','Sóng'],['wait',X(2,V('Độ trễ'))],['sety',25],['push','C','Dãy'],C('Đã qua',1),['wait',V('Độ trễ')],['sety',-25]],
[2,['flag'],['sety',-25]],[3,['flag'],['sety',-25]],[4,['flag'],['sety',-25]]
],
gestures:[T([H(1),H(0),D(2.7)],{Nhịp:2,'Đã qua':3,list:'A,B,C',thirdY:-25,fourthY:-25,fifthY:-25,Bận:0}),T([H(0),D(2)],{Nhịp:1,'Đã qua':3,list:'A,B,C',thirdY:-25,fourthY:-25,fifthY:-25,Bận:0}),T([H(1),H(0),D(2.5),H(0),D(2.5)],{Nhịp:2,'Đã qua':3,list:'A,B,C',Bận:0})],
bug:s=>bad(s,r=>r[0]==='wait'&&r[1]?.[0]==='×',['wait',0]),criteria:['Chỉnh hai độ trễ thực trước khi chạy','Ba lá nhô lên nối tiếp theo đúng một nhịp','Cả ba hạ về mặt ao, danh sách A B C','Sóng sai · lá C xuất hiện ngay','Bỏ thời gian chờ 2 nhịp của Lá C.'],hint:'Lá thứ tư:Thêm lá D trễ 3 nhịp.'
},
{
id:'S047',bg:'bien-dao',positions:[[-185,-75],[170,-130],[-105,35],[30,35],[155,35]],sizes:[24,26,100,100,100],vars:['A','B','C','Nút','Kết quả','Bận'],hiddenVars:['A','B','C','Nút','Bận'],varPositions:{'Kết quả':[6,6]},lists:{Dãy:[],X:[-105,30,155],Y:[-25,-25,-25]},visibleLists:{Dãy:[330,6,145,95]},guide:'Ba phao A B C có hai mũi tên. Chạm từng phao để đổi đường: A→B/C, B→C/A, C→Ra/B. Bấm Cá xuất phát thuyền tại A rồi theo lựa chọn tại từng phao. Gặp phao đã ghé thì dừng, đánh dấu vòng lặp; tới Ra thì thoát. Chỉ đổi mũi tên khi dừng.',
scripts:[
[1,['flag'],S('A',2),S('B',3),S('C',4),S('Nút',1),S('Kết quả','Chờ'),S('Bận',0),['wipe','Dãy']],
[2,['flag'],['wear','Một']],[3,['flag'],['wear','Một']],[4,['flag'],['wear','Một']],
[2,['click'],['if',E(V('Bận'),0),[S('A',M(5,V('A'))),['nextCostume']]]],
[3,['click'],['if',E(V('Bận'),0),[S('B',M(4,V('B'))),['nextCostume']]]],
[4,['click'],['if',E(V('Bận'),0),[S('C',M(6,V('C'))),['nextCostume']]]],
[1,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Nút',1),S('Kết quả','Đi'),['wipe','Dãy'],['send','Theo luồng'],S('Bận',0)]]],
[0,['flag'],['go',-185,-75]],
[0,['receive','Theo luồng'],['go',-185,-75],['until',or(E(V('Nút'),4),['contains',V('Nút'),'Dãy']),[['glide',.45,I(V('Nút'),'X'),I(V('Nút'),'Y')],['push',V('Nút'),'Dãy'],['either',E(V('Nút'),1),[S('Nút',V('A'))],[['either',E(V('Nút'),2),[S('Nút',V('B'))],[S('Nút',V('C'))]]]]]],['either',E(V('Nút'),4),[['glide',.45,190,-60],S('Kết quả','Thoát')],[['glide',.45,I(V('Nút'),'X'),I(V('Nút'),'Y')],S('Kết quả','Lặp'),['effect','color',35]]],['say',V('Kết quả')],['effect','color',0]]
],
gestures:[T([H(1),D(3.3)],{'Kết quả':'Thoát',A:2,B:3,C:4,list:'1,2,3',x:190,y:-60}),T([H(2),H(1),D(2.4)],{'Kết quả':'Thoát',A:3,list:'1,3',x:190}),T([H(3),H(1),D(2.5)],{'Kết quả':'Lặp',B:1,list:'1,2',x:-105,y:-25}),T([H(4),H(1),D(3.3)],{'Kết quả':'Lặp',C:2,list:'1,2,3',x:30,y:-25})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Nút'&&r[2]?.[1]==='A',S('Nút',3)),criteria:['Mỗi phao đổi điểm đến và giữ cấu hình riêng','Thuyền theo điểm đến thực, ghi thứ tự ghé','Phát hiện lặp bằng danh sách; phân biệt Ra và Lặp','Bỏ bến B · A luôn trỏ C','Thay Nút = A bằng Nút = 3.'],hint:'Phao thứ tư:Thêm phao D và cập nhật tọa độ cùng điểm thoát.',printCompact:true
},
{
id:'S080',bg:'duoi-bien',positions:[[-120,-30],[120,-30],[0,100]],sizes:[31,31,100],vars:['Vai','Lượt'],guide:'Chạm Bong bóng để đổi vai Cá/Rùa. Người kể đứng bên trái, nhân vật trong mơ đứng bên phải. Mỗi lần đổi hai bạn tự đổi chỗ và lời. Bấm người kể để kể đúng vai, bấm bong bóng lần nữa trở về.',
scripts:[
[2,['flag'],S('Vai',1),S('Lượt',0),['wear','Một']],
[0,['flag'],['go',-120,-30]],[1,['flag'],['go',120,-30]],
[2,['click'],S('Vai',M(3,V('Vai'))),C('Lượt',1),['nextCostume'],['send','Đổi']],
[0,['receive','Đổi'],['x',X(120,M(X(2,V('Vai')),3))],['either',E(V('Vai'),1),[['say','Cá kể: mình vừa tỉnh!']],[['say','']]]],
[1,['receive','Đổi'],['x',X(-120,M(X(2,V('Vai')),3))],['either',E(V('Vai'),2),[['say','Rùa kể: Cá đang mơ.']],[['say','']]]],
[0,['click'],['if',E(V('Vai'),1),[['say','Cá kể: mình vừa tỉnh!']]]],
[1,['click'],['if',E(V('Vai'),2),[['say','Rùa kể: Cá đang mơ.']]]]
],
gestures:[T([H(2),H(1)],{Vai:2,Lượt:1,x:120,other:-120,thirdWear:2,say:'Rùa kể: Cá đang mơ.'}),T([H(2),H(2),H(0)],{Vai:1,Lượt:2,x:-120,other:120,thirdWear:1,say:'Cá kể: mình vừa tỉnh!'}),T([H(0)],{Vai:1,Lượt:0,say:'Cá kể: mình vừa tỉnh!'}),T([H(2),H(0),H(1)],{Vai:2,Lượt:1,say:'Rùa kể: Cá đang mơ.'})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Vai'&&Array.isArray(r[2]),S('Vai',1)),criteria:['Bong bóng đổi vai theo trạng thái trước','Hai nhân vật đổi vị trí và lời thoại đúng vai','Trở lại vai kể ban đầu khi đổi lần nữa','Không đổi vai · luôn là Cá','Đặt Vai bằng 1 thay vì 3 − Vai.'],hint:'Kể thêm:Thêm lượt kể cho một nhân vật khác.'
},
{
id:'S081',bg:'duong-pho',positions:[[-165,-115],[-165,-30],[145,-120]],sizes:[26,28,100],vars:['Túi','Bến','Bận'],hiddenVars:['Bận'],varPositions:{Túi:[165,6],Bến:[165,34]},lists:{Dãy:[],Vật:['Nước','Bản đồ','Cả hai']},visibleLists:{Dãy:[6,6,150,100]},guide:'Bấm Trạm đổi hành lý Nước, Bản đồ hoặc Cả hai. Bấm Bạn nhỏ xuất phát. Thiếu bản đồ xe dừng bến tìm đường; thiếu nước dừng bến nghỉ; có cả hai tới đích. Nhật ký ghi vật đã mang.',
scripts:[
[2,['flag'],S('Túi',1),S('Bến','Chờ'),S('Bận',0),['wipe','Dãy'],['wear','Một']],
[2,['click'],['if',E(V('Bận'),0),[S('Túi',A(1,mod(V('Túi'),3))),['nextCostume']]]],
[0,['click'],['if',E(V('Bận'),0),[S('Bận',1),['send','Đi'],S('Bận',0)]]],
[1,['receive','Đi'],['go',-165,-30],['wipe','Dãy'],['push',I(V('Túi'),'Vật'),'Dãy'],['either',E(V('Túi'),1),[['glide',.6,-60,-30],S('Bến','Tìm đường')],[['either',E(V('Túi'),2),[['glide',.8,45,-30],S('Bến','Nghỉ')],[['glide',1.1,145,-30],S('Bến','Đích')]]]],['say',V('Bến')]],
[1,['flag'],['go',-165,-30]]
],
gestures:[T([H(0),D(1.6)],{Túi:1,Bến:'Tìm đường',other:-60,list:'Nước'}),T([H(2),H(0),D(1.7)],{Túi:2,Bến:'Nghỉ',other:45,list:'Bản đồ'}),T([H(2),H(2),H(0),D(2)],{Túi:3,Bến:'Đích',other:145,list:'Cả hai'}),T([H(0),D(1.6),H(2),H(0),D(1.7)],{Túi:2,Bến:'Nghỉ',list:'Bản đồ'})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Túi'&&r[2]===1,E(V('Túi'),2),'condition'),criteria:['Chọn ba bộ hành lý có hình khác nhau','Xe tới bến tùy vật còn thiếu','Nhật ký giữ đúng hành lý của lượt mới','Nhầm vật thiếu · nước bị coi như bản đồ','Đổi điều kiện Túi = 1 thành Túi = 2.'],hint:'Hành lý mới:Thêm áo mưa và một bến tương ứng.'
},
{
id:'S082',bg:'dong-co',positions:[[-95,-15],[100,40],[0,-120]],sizes:[35,25,100],vars:['Rõ','Bước','Gần','Xa'],lists:{Dãy:[]},visibleLists:{Dãy:[330,6,140,90]},guide:'Giữ Mốc để tan sương từng bước. Bạn gần (Chim) hiện rõ sau bước 2, bạn xa (Bướm) hiện sau bước 4. Thả tay giữa chừng, trạng thái được giữ; giữ tiếp tới đủ 4. Cờ xanh làm sương trở lại.',
scripts:[
[2,['flag'],S('Rõ',0),S('Bước',0),S('Gần',0),S('Xa',0),['wipe','Dãy']],
[0,['flag'],['effect','ghost',100]],[1,['flag'],['effect','ghost',100]],
[2,['click'],['until',or(not(['pressed']),E(V('Bước'),4)),[['wait',.7],['if',['pressed'],[C('Bước',1),S('Rõ',X(25,V('Bước'))),['send','Tan']]]]]],
[0,['receive','Tan'],['effect','ghost',M(100,X(50,V('Bước')))],['if',E(V('Bước'),2),[S('Gần',1),['push','Chim','Dãy']]]],
[1,['receive','Tan'],['effect','ghost',M(100,X(25,V('Bước')))],['if',E(V('Bước'),4),[S('Xa',1),['push','Bướm','Dãy']]]]
],
gestures:[T([{hold:{actor:2,x:0,y:-120,until:{Bước:2}}}],{Bước:2,Rõ:50,Gần:1,Xa:0,list:'Chim',ghost:0,otherGhost:50}),T([{hold:{actor:2,x:0,y:-120,until:{Bước:4}}}],{Bước:4,Rõ:100,Gần:1,Xa:1,list:'Chim,Bướm',ghost:0,otherGhost:0}),T([{hold:{actor:2,x:0,y:-120,until:{Bước:1}}}],{Bước:1,Gần:0,Xa:0,list:'',ghost:50,otherGhost:75}),T([{hold:{actor:2,x:0,y:-120,until:{Bước:2}}},{hold:{actor:2,x:0,y:-120,until:{Bước:4}}}],{Bước:4,list:'Chim,Bướm'})],
bug:s=>bad(s,r=>r[0]==='effect'&&r[1]==='ghost'&&r[2]?.[0]==='-'&&r[2]?.[2]?.[1]===50,['effect','ghost',M(100,X(25,V('Bước')))]),criteria:['Giữ tay theo nhịp, nhả không tăng bước','Chim gần rõ trước Bướm xa; hiệu ứng mờ thực','Nhật ký đúng một lần mỗi bạn, dừng ở 4','Sương sai · hai bạn cùng tốc độ','Đổi hệ số 50 của Chim thành 25.'],hint:'Sương dày:Thử 6 bước, bạn gần rõ sau 3.'
},
{
id:'S098',bg:'dong-co',positions:[[-25,40],[25,65],[0,-125],[-25,-20],[25,-20]],sizes:[27,23,95,100,100],layers:[3,2,5,4,1],vars:['Người xem','Gần x','Xa x','Lớp','Chênh','Đang kéo'],hiddenVars:['Đang kéo'],varPositions:{'Người xem':[6,6],'Gần x':[155,6],'Xa x':[300,6],Lớp:[155,34],Chênh:[6,34]},guide:'Kéo Mốc người xem theo hàng ngang −70 đến 70. Cảnh gần là tảng đá A, dịch ngược 2 lần; cảnh xa là bụi cây B, dịch ngược một lần với độ lệch đầu. Khi hai tâm vượt nhau đổi thứ tự lớp; Chim/Bướm theo cảnh tương ứng. Thả ra xem độ lệch.',
scripts:[
[2,['flag'],S('Người xem',0),S('Gần x',-25),S('Xa x',25),S('Chênh',abs(M(V('Gần x'),V('Xa x')))),S('Lớp','B trước'),S('Đang kéo',0),['go',0,-125],['send','Cập nhật']],
[2,['click'],S('Đang kéo',1),['until',not(['pressed']),[S('Người xem',['mx']),['if',G(V('Người xem'),70),[S('Người xem',70)]],['if',L(V('Người xem'),-70),[S('Người xem',-70)]],['x',V('Người xem')],S('Gần x',M(-25,X(2,V('Người xem')))),S('Xa x',M(25,V('Người xem'))),S('Chênh',abs(M(V('Gần x'),V('Xa x')))),['send','Cập nhật']]],S('Đang kéo',0)],
[3,['receive','Cập nhật'],['x',V('Gần x')],['either',G(V('Gần x'),V('Xa x')),[['front','front'],S('Lớp','A trước')],[['front','back'],S('Lớp','B trước')]]],
[4,['receive','Cập nhật'],['x',V('Xa x')],['either',G(V('Gần x'),V('Xa x')),[['front','back']],[['front','front']]]],
[0,['receive','Cập nhật'],['x',V('Gần x')],['size',A(27,['/',abs(V('Người xem')),7])],['sety',40]],
[1,['receive','Cập nhật'],['x',V('Xa x')],['size',23],['sety',65]]
],
gestures:[T([drag(2,[0,-125],[50,-125]),D(.5)],{'Người xem':50,'Gần x':-125,'Xa x':-25,Chênh:100,Lớp:'B trước',fourthX:-125,fifthX:-25,x:-125,other:-25,layerAhead:0}),T([drag(2,[0,-125],[-60,-125]),D(.5)],{'Người xem':-60,'Gần x':95,'Xa x':85,Chênh:10,Lớp:'A trước',fourthX:95,fifthX:85,layerAhead:1}),T([drag(2,[0,-125],[100,-125]),D(.5)],{'Người xem':70,'Gần x':-165,'Xa x':-45,Chênh:120}),T([drag(2,[0,-125],[50,-125]),drag(2,[50,-125],[-60,-125]),D(.5)],{'Người xem':-60,'Gần x':95,'Xa x':85,Lớp:'A trước',layerAhead:1})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Gần x'&&Array.isArray(r[2]),S('Gần x',M(-25,V('Người xem')))),criteria:['Kéo người xem, kẹp vị trí trong vùng an toàn','Tọa độ gần dịch gấp đôi xa','Đổi lớp thực theo phía nhìn, đo chênh lệch','Mất chiều sâu · gần dịch bằng xa','Bỏ hệ số 2 ở dịch chuyển cảnh gần.'],hint:'Thêm lớp trung:Thử một cảnh dịch 1,5 lần.',printCompact:true
},
{
id:'S099',bg:'lop-hoc',positions:[[-170,-125],[0,-110],[0,35],[0,35],[150,-125],[0,35]],sizes:[25,24,100,60,100,60],layers:[4,5,1,3,4,2],vars:['Khoảng','Bóng','Chuẩn','Sai','Mở','Đang kéo'],hiddenVars:['Đang kéo'],guide:'Kéo Đèn ngang từ x=−100 đến 100. Khoảng cách tới mốc bên trái x=−140 là x đèn +140; bóng trên rèm có cỡ 8400/khoảng cách, làm tròn. Bấm thẻ chọn bóng mẫu 60, 70, 105; kéo đèn cho cỡ bóng trùng mẫu (sai ≤1), rồi bấm Bạn nhỏ mở màn. Cờ xanh đặt lại.',
scripts:[
[1,['flag'],['go',0,-110],S('Khoảng',140),S('Bóng',60),S('Đang kéo',0),S('Mở',0),S('Chuẩn',60),S('Sai',0),['send','Mẫu'],['send','Chiếu']],
[1,['click'],['if',E(V('Mở'),0),[S('Đang kéo',1),['until',not(['pressed']),[['x',['mx']],['if',G(['pos'],100),[['x',100]]],['if',L(['pos'],-100),[['x',-100]]],S('Khoảng',A(['pos'],140)),S('Bóng',['round',['/',8400,V('Khoảng')]]),S('Sai',abs(M(V('Bóng'),V('Chuẩn')))),['send','Chiếu']]],S('Đang kéo',0)]]],
[4,['flag'],['wear','Một']],
[4,['click'],['if',E(V('Mở'),0),[['nextCostume'],S('Chuẩn',I(['costume','number'],'Cỡ mẫu')),S('Sai',abs(M(V('Bóng'),V('Chuẩn')))),['send','Mẫu']]]],
[3,['receive','Chiếu'],['size',V('Bóng')],['effect','ghost',20]],
[2,['receive','Mẫu'],['wear','Một'],['send','Mẫu cỡ']],
[2,['receive','Mở màn'],['wear','Hai']],
[0,['click'],['if',E(V('Đang kéo'),0),[['either',L(V('Sai'),2),[S('Mở',1),['send','Mở màn'],['say','Trùng mẫu!']],[['say',J('Còn lệch ',V('Sai'))]]]]]],
[3,['receive','Mở màn'],['effect','ghost',0]],
[5,['receive','Mẫu cỡ'],['size',V('Chuẩn')],['effect','ghost',10]]
],lists:{'Cỡ mẫu':[60,70,105]},
gestures:[T([H(4),drag(1,[0,-110],[-20,-110]),H(0)],{Chuẩn:70,Khoảng:120,Bóng:70,Sai:0,Mở:1,fourthSize:70,sixthSize:70,thirdWear:2}),T([H(4),H(0)],{Chuẩn:70,Khoảng:140,Bóng:60,Sai:10,Mở:0,thirdWear:1}),T([H(4),H(4),drag(1,[0,-110],[-60,-110]),H(0)],{Chuẩn:105,Khoảng:80,Bóng:105,Sai:0,Mở:1,fourthSize:105,sixthSize:105}),T([drag(1,[0,-110],[100,-110]),H(0)],{Chuẩn:60,Khoảng:240,Bóng:35,Sai:25,Mở:0,fourthSize:35})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Bóng'&&Array.isArray(r[2]),S('Bóng',60)),criteria:['Kéo đèn và tính khoảng cách có giới hạn','Bóng đổi kích cỡ theo khoảng cách nghịch, làm tròn','So mẫu đang chọn, chỉ mở màn đúng kích thước','Bóng bất động · luôn cỡ 60','Thay công thức bằng 60.'],hint:'Mẫu mới:Thêm cỡ 84, tìm tọa độ đèn tương ứng.',printCompact:true
}
,
{
id:'S122',bg:'ao-sen',positions:[[-135,-45],[135,-45],[0,95]],sizes:[31,28,70],layers:[3,3,2],vars:['Mái','Ao','Đích'],hiddenVars:['Đích'],guide:'Bấm Chuông (mái hiên) hoặc Nốt nhạc (ao) để giọt rơi tới nguồn đã chọn. Mỗi nơi có bộ đếm riêng và sáng khi nhận giọt. Không dùng âm thanh. Cờ xanh xóa cả hai đếm.',
scripts:[
[2,['flag'],S('Mái',0),S('Ao',0),S('Đích',0),['go',0,95]],
[0,['click'],['if',E(V('Đích'),0),[S('Đích',-135),C('Mái',1),['send','Rơi'],['effect','brightness',35]]]],
[1,['click'],['if',E(V('Đích'),0),[S('Đích',135),C('Ao',1),['send','Rơi'],['effect','brightness',35]]]],
[2,['receive','Rơi'],['go',0,95],['glide',.4,V('Đích'),0],S('Đích',0)],
[0,['flag'],['effect','brightness',0]],[1,['flag'],['effect','brightness',0]]
],
gestures:[T([H(0),D(.8),H(1),D(.8)],{Mái:1,Ao:1,thirdX:135,thirdY:0,brightness:35,otherBrightness:35}),T([H(0),D(.8),H(0),D(.8)],{Mái:2,Ao:0,thirdX:-135,otherBrightness:0}),T([H(1),D(.8)],{Mái:0,Ao:1,thirdX:135,brightness:0})],
bug:s=>bad(s,r=>r[0]==='add'&&r[1]==='Ao',C('Mái',1)),criteria:['Chọn đúng một nơi nhận giọt','Giọt di chuyển thật đến nơi đó và đèn báo sáng','Hai số đếm riêng, chọn lặp không trộn nguồn','Nhầm nguồn · ao tăng mái','Thay tăng Ao bằng tăng Mái.'],hint:'Mưa ba nơi:Thêm một vùng nhận và bộ đếm riêng.'
},
{
id:'S123',bg:'khu-vuon',positions:[[-155,-100],[0,0],[155,-100]],sizes:[32,35,85],vars:['Đổi','Nhịp','Màu'],guide:'Bấm Bướm chọn có/không đổi màu; bấm Hoa bắt đầu bốn nhịp hình. Nốt nhạc đi 4 nấc, không đổi độ dài; nếu chọn đổi thì từ nhịp 3, đổi màu. Không phát nhạc.',
scripts:[
[0,['flag'],S('Đổi',0),S('Nhịp',0),S('Màu',0)],
[0,['click'],S('Đổi',M(1,V('Đổi')))],
[2,['click'],['send','Chạy']],
[1,['receive','Chạy'],['go',-120,0],['effect','color',0],S('Màu',0),S('Nhịp',0),['repeat',4,[C('Nhịp',1),['if',and(E(V('Đổi'),1),E(V('Nhịp'),3)),[S('Màu',80),['effect','color',V('Màu')]]],['dx',60],['wait',.25]]]]
],
gestures:[T([H(0),H(2),D(1.8)],{Đổi:1,Nhịp:4,Màu:80,other:120,otherColor:80}),T([H(2),D(1.8)],{Đổi:0,Nhịp:4,Màu:0,other:120,otherColor:0}),T([H(0),H(2),D(1.8),H(0),H(2),D(1.8)],{Đổi:0,Nhịp:4,Màu:0,other:120})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Nhịp'&&r[2]===3,E(V('Nhịp'),5),'condition'),criteria:['Chọn đổi hoặc giữ màu','Nốt đi đủ bốn nấc cùng độ dài','Đổi màu ở nhịp ba, chọn lại được','Không đổi màu · nhịp 5 không có','Đổi điều kiện nhịp 3 thành 5.'],hint:'Đổi ở nhịp khác:Thử đổi khi Nhịp = 2.'
},
{
id:'S137',bg:'dong-co',positions:[[0,-115],[0,65],[0,-15],[-130,0],[130,0]],sizes:[27,25,65,70,70],layers:[5,4,1,2,2],vars:['Vị trí','Trái','Phải','Cân','Bên'],varPositions:{'Vị trí':[6,6],Trái:[155,6],Phải:[300,6],Cân:[6,34],Bên:[155,34]},guide:'Kéo Ong ngang hàng dưới từ −150 đến 150. Hai bảng Trái/Phải đổi độ sáng và kích cỡ theo khoảng cách: Trái=50−x/3, Phải=100−Trái. Nốt nhạc dịch về phía mạnh hơn; ở tâm Hoa, hai bên cân bằng. Đây là tín hiệu thị giác, không phát âm thanh.',
scripts:[
[0,['flag'],['go',0,-115],S('Vị trí',0),['send','Cập nhật']],
[0,['click'],['until',not(['pressed']),[S('Vị trí',['mx']),['if',G(V('Vị trí'),150),[S('Vị trí',150)]],['if',L(V('Vị trí'),-150),[S('Vị trí',-150)]],['x',V('Vị trí')],['send','Cập nhật']]]],
[2,['receive','Cập nhật'],S('Trái',['round',M(50,['/',V('Vị trí'),3])]),S('Phải',M(100,V('Trái'))),S('Cân',M(V('Phải'),V('Trái'))),['either',E(V('Cân'),0),[S('Bên','Cân bằng')],[['either',L(V('Cân'),0),[S('Bên','Trái')],[S('Bên','Phải')]]]],['send','Hiện']],
[3,['receive','Hiện'],['size',A(40,V('Trái'))],['effect','brightness',['/',M(V('Trái'),50),3]]],
[4,['receive','Hiện'],['size',A(40,V('Phải'))],['effect','brightness',['/',M(V('Phải'),50),3]]],
[1,['receive','Hiện'],['x',['round',X(.6,V('Vị trí'))]]]
],
gestures:[T([drag(0,[0,-115],[-120,-115]),D(.5)],{'Vị trí':-120,Trái:90,Phải:10,Cân:-80,Bên:'Trái',fourthSize:130,fifthSize:50,x:-120,other:-72}),T([drag(0,[0,-115],[120,-115]),D(.5)],{Trái:10,Phải:90,Cân:80,Bên:'Phải',fourthSize:50,fifthSize:130,other:72}),T([drag(0,[0,-115],[-90,-115]),drag(0,[-90,-115],[0,-115]),D(.5)],{Trái:50,Phải:50,Cân:0,Bên:'Cân bằng',fourthSize:90,fifthSize:90}),T([drag(0,[0,-115],[180,-115]),D(.5)],{'Vị trí':150,Trái:0,Phải:100,x:150})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Trái',S('Trái',['round',A(50,['/',V('Vị trí'),3])])),criteria:['Kéo ngang và chặn biên trái/phải','Hai mức cộng đúng 100, kích cỡ và sáng thay thật','Cân khi x=0, nghiêng theo phía người kéo','Tín hiệu ngược · cộng x/3','Đổi 50−x/3 thành 50+x/3.'],hint:'Vùng hẹp:Giới hạn ±100, sửa công thức tỉ lệ.',printCompact:true
},
{
id:'S138',bg:'ao-sen',positions:[[-170,-125],[170,-125],[0,75],[125,65]],sizes:[27,24,50,100],vars:['Mức','Nhịp','Khoảng','Đã rơi','Bận'],hiddenVars:['Bận'],lists:{Dãy:[]},visibleLists:{Dãy:[6,6,139,100]},varPositions:{Mức:[155,6],Nhịp:[155,34],Khoảng:[290,6],'Đã rơi':[290,34]},guide:'Bấm Mây chọn 2 hoặc 4 giọt mưa dày ở giữa cơn. Bấm Cá: 2 giọt cách nhau 0,7 giây, rồi 2/4 giọt cách 0,25 giây, cuối cùng 2 giọt cách 0,7 giây. Nốt nhạc chỉ báo số giọt bằng hình và chữ, không phát âm thanh.',
scripts:[
[0,['flag'],S('Mức',2),S('Bận',0),S('Nhịp',0),S('Khoảng',0),S('Đã rơi',0),['wipe','Dãy']],
[3,['flag'],['wear','Một']],
[3,['click'],['if',E(V('Bận'),0),[S('Mức',M(6,V('Mức'))),['nextCostume']]]],
[0,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Nhịp',0),S('Đã rơi',0),['wipe','Dãy'],['send','Cơn'],S('Bận',0)]]],
[2,['flag'],['go',0,75],['hide']],
[2,['receive','Cơn'],['show'],['repeat',A(4,V('Mức')),[C('Nhịp',1),['either',and(G(V('Nhịp'),2),L(V('Nhịp'),A(3,V('Mức')))),[S('Khoảng',.25)],[S('Khoảng',.7)]],['go',0,75],['wait',V('Khoảng')],['glide',.16,0,-65],C('Đã rơi',1),['push',V('Khoảng'),'Dãy'],['together','Giọt']]],['hide']],
[1,['receive','Giọt'],['say',J('Giọt ',V('Đã rơi'))],['effect','brightness',35]],
[1,['flag'],['effect','brightness',0]]
],
gestures:[T([H(3),H(0),D(5.8)],{Mức:4,Nhịp:8,'Đã rơi':8,Khoảng:.7,list:'0.7,0.7,0.25,0.25,0.25,0.25,0.7,0.7',Bận:0,thirdVisible:0}),T([H(0),D(5.2)],{Mức:2,Nhịp:6,'Đã rơi':6,list:'0.7,0.7,0.25,0.25,0.7,0.7',thirdVisible:0}),T([H(3),H(0),D(5.8),{waitVar:{Bận:0}},H(3),H(0),D(5.2),{waitVar:{Bận:0}}],{Mức:2,'Đã rơi':6,list:'0.7,0.7,0.25,0.25,0.7,0.7',Bận:0})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Khoảng'&&r[2]===.25,S('Khoảng',.7)),criteria:['Chọn độ dài giai đoạn mưa dày','Chờ khoảng khác nhau và rơi đúng số giọt','Nhật ký thưa/dày/thưa, hết cơn ẩn giọt','Mưa không dày · khoảng luôn 0,7','Đổi khoảng của mưa dày thành 0,7.'],hint:'Mưa dài:Thêm mức 6 giọt dày và kiểm nhật ký.'
},
{
id:'S139',bg:'lop-hoc',positions:[[0,10],[-170,-125],[170,-125],[-105,55],[105,55]],sizes:[35,27,24,115,115],vars:['A','B','Ghép','i','Bận'],hiddenVars:['i','Bận'],varPositions:{A:[6,6],B:[125,6],Ghép:[250,6]},lists:{A1:[1,2,3],A2:[2,3,4],B1:[3,4,2],B2:[4,1,2],Trái:[],Phải:[],Dãy:[]},visibleLists:{Dãy:[155,225,165,110]},guide:'Chọn thẻ đoạn A hoặc B: mỗi đoạn là 3 số tượng trưng 3 tín hiệu màu. Bấm Bạn nhỏ: nếu số cuối A bằng số đầu B thì ghép thành 5 số (chỉ giữ một số nối), nếu khác báo không khớp. Không phát giai điệu.',
scripts:[
[1,['flag'],S('A',1),S('B',1),S('Ghép','Chờ'),S('Bận',0),['wipe','Dãy']],
[3,['flag'],['wear','Một']],[4,['flag'],['wear','Một']],
[3,['click'],['if',E(V('Bận'),0),[S('A',M(3,V('A'))),['nextCostume']]]],
[4,['click'],['if',E(V('Bận'),0),[S('B',M(3,V('B'))),['nextCostume']]]],
[1,['click'],['if',E(V('Bận'),0),[S('Bận',1),['wipe','Dãy'],['wipe','Trái'],['wipe','Phải'],S('i',1),['repeat',3,[['either',E(V('A'),1),[['push',I(V('i'),'A1'),'Trái']],[['push',I(V('i'),'A2'),'Trái']]],['either',E(V('B'),1),[['push',I(V('i'),'B1'),'Phải']],[['push',I(V('i'),'B2'),'Phải']]],C('i',1)]],['either',E(I(3,'Trái'),I(1,'Phải')),[S('Ghép','Khớp'),S('i',1),['repeat',3,[['push',I(V('i'),'Trái'),'Dãy'],C('i',1)]],S('i',2),['repeat',2,[['push',I(V('i'),'Phải'),'Dãy'],C('i',1)]],['send','Hiện']],[S('Ghép','Không khớp'),['together','Sai']]],S('Bận',0)]]],
[0,['receive','Hiện'],S('i',1),['repeat',5,[['effect','color',X(35,I(V('i'),'Dãy'))],['say',I(V('i'),'Dãy')],C('i',1),['wait',.2]]]],
[2,['receive','Sai'],['say','Đổi đoạn B hoặc A.']]
],
gestures:[T([H(1),D(2)],{A:1,B:1,Ghép:'Khớp',list:'1,2,3,4,2',say:'2'}),T([H(4),H(1),D(.5)],{A:1,B:2,Ghép:'Không khớp',list:''}),T([H(3),H(4),H(1),D(2)],{A:2,B:2,Ghép:'Khớp',list:'2,3,4,1,2'}),T([H(3),H(1),D(.5)],{A:2,B:1,Ghép:'Không khớp',list:''})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='i'&&r[2]===2,S('i',1)),criteria:['Chọn độc lập A/B','So đúng số cuối và số đầu','Ghép 5 số không lặp số nối hoặc báo khác','Lặp điểm nối · bắt đầu B tại 1','Đặt i=1 trước khi lấy hai phần tử B.'],hint:'Đoạn dài:Thử mỗi đoạn 4 số và chỉ bỏ một số nối.',printCompact:true
},
{
id:'S171',bg:'san-truong',positions:[[-100,-30],[-170,-125],[170,-125]],sizes:[12,27,75],layers:[4,2,2],pen:true,vars:['Lõm'],guide:'Bấm Thỏ đổi độ lõm 30 hoặc 60. Bấm Cờ để Bút vẽ đường biên từ (-100,-30) lên (-100,60), qua (100,60), lõm vào giữa tại (100−Lõm,15), ra (100,-30), trở về đầu. Thay nét cũ khi chọn lại.',
scripts:[
[1,['flag'],S('Lõm',30)],
[1,['click'],S('Lõm',M(90,V('Lõm')))],
[2,['click'],['send','Vẽ']],
[0,['flag'],['clear'],['up'],['go',-100,-30]],
[0,['receive','Vẽ'],['clear'],['up'],['go',-100,-30],['width',4],['penColor','#ce7651'],['down'],['go',-100,60],['go',100,60],['go',M(100,V('Lõm')),15],['go',100,-30],['go',-100,-30],['up']]
],
gestures:[T([H(2)],{Lõm:30,lines:5,penLength:598.1665382639,x:-100,y:-30}),T([H(1),H(2)],{Lõm:60,lines:5,penLength:640,x:-100,y:-30}),T([H(2),H(1),H(2),H(1),H(2)],{Lõm:30,lines:5,penLength:598.1665382639})],
bug:s=>bad(s,r=>r[0]==='go'&&Array.isArray(r[1])&&r[2]===15,['go',100,15]),criteria:['Chọn một trong hai độ lõm','Đi vòng biên và rẽ vào giữa cạnh phải','Khép nét chữ V, thay nét cũ','Mất đuôi V · không lõm','Thay x=100−Lõm bằng x=100.'],hint:'Cờ dài:Thay hai điểm trái bằng x=-140, giữ đuôi V.'
},
{
id:'S190',bg:'duong-pho',positions:[[-150,-55],[193,-125],[-100,-125],[0,-125],[100,-125]],sizes:[12,25,100,100,100],layers:[4,2,2,2,2],pen:true,vars:['i','Cao','Tổng'],hiddenVars:['i','Cao'],lists:{Dãy:[40,40,40]},visibleLists:{Dãy:[6,6,116,85]},varPositions:{Tổng:[145,6]},guide:'Bấm từng thẻ lô A/B/C để chọn cao 40,80,120, rồi Xe nhỏ vẽ lại. Bút đi dọc đường chân trời từ x=-150, mỗi lô rộng 100, đỉnh y=-55+Cao. Nối tiếp các đỉnh theo chiều cao mới và khép bằng đường đất chung.',
scripts:[
[1,['flag'],['wipe','Dãy'],['repeat',3,[['push',40,'Dãy']]],S('Tổng',0),['send','Vẽ']],
[2,['flag'],['wear','Một']],[3,['flag'],['wear','Một']],[4,['flag'],['wear','Một']],
[2,['click'],['nextCostume'],['replace',1,X(40,['costume','number']),'Dãy']],
[3,['click'],['nextCostume'],['replace',2,X(40,['costume','number']),'Dãy']],
[4,['click'],['nextCostume'],['replace',3,X(40,['costume','number']),'Dãy']],
[1,['click'],['send','Vẽ']],
[0,['receive','Vẽ'],['clear'],['up'],['go',-150,-55],['penColor','#195f86'],['width',4],['down'],S('i',1),S('Tổng',0),['repeat',3,[S('Cao',I(V('i'),'Dãy')),['sety',A(-55,V('Cao'))],['dx',100],C('Tổng',V('Cao')),C('i',1)]],['sety',-55],['x',-150],['up']]
],
gestures:[T([H(2),H(3),H(3),H(1)],{Tổng:240,list:'80,120,40',lines:8,penLength:840,thirdWear:2,fourthWear:3}),T([H(1)],{Tổng:120,list:'40,40,40',penLength:680}),T([H(4),H(4),H(1)],{Tổng:200,list:'40,40,120',penLength:840}),T([H(2),H(2),H(1),H(2),H(1)],{Tổng:120,list:'40,40,40',penLength:680})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Cao',S('Cao',I(1,'Dãy'))),criteria:['Chọn chiều cao từng lô độc lập','Bút lấy đúng chiều cao theo chỉ số và nối các đỉnh','Đường đất liên tục, thay bản vẽ cũ','Mọi nhà bằng lô đầu · đọc sai chỉ số','Đổi chỉ số i thành 1.'],hint:'Lô thứ tư:Đổi chiều ngang còn 75 bước và thêm lô D.',printCompact:true
},
{
id:'S191',bg:'khu-vuon',positions:[[0,-80],[0,10],[-85,0],[120,-125],[0,-128]],sizes:[11,24,100,100,100],layers:[5,4,1,4,4],pen:true,vars:['Đã','i','X','Y','Khép'],hiddenVars:['i','X','Y'],lists:{Dãy:[],YY:[],Điểm:[]},varPositions:{Đã:[6,6],Khép:[145,6]},guide:'Bấm 3 điểm khác nhau trên vùng cánh trái (x<−10). Bút bắt đầu tại (0,−80), nối 3 điểm và lưu x/y. Bấm nút SOI: đi đến (0,80), đọc các điểm theo thứ tự ngược và đổi dấu x để vẽ cánh phải, rồi khép về (0,−80). Hoa xóa bản vẽ.',
scripts:[
[4,['flag'],['send','Xóa']],
[4,['click'],['send','Xóa']],
[0,['receive','Xóa'],['clear'],['up'],['go',0,-80],['penColor','#427a91'],['width',4],S('Đã',0),S('Khép',0),['wipe','Dãy'],['wipe','YY'],['wipe','Điểm']],
[2,['click'],['if',L(V('Đã'),3),[S('X',['round',['mx']]),S('Y',['round',['my']]),['if',and(L(V('X'),-10),not(['contains',J(J(V('X'),'/'),V('Y')),'Điểm'])),[['push',J(J(V('X'),'/'),V('Y')),'Điểm'],['push',V('X'),'Dãy'],['push',V('Y'),'YY'],C('Đã',1),['send','Đỉnh']]]]]],
[0,['receive','Đỉnh'],['down'],['go',V('X'),V('Y')],['up']],
[3,['click'],['if',and(E(V('Đã'),3),E(V('Khép'),0)),[S('Khép',1),['send','Soi']]]],
[0,['receive','Soi'],['down'],['go',0,80],S('i',3),['repeat',3,[['go',X(-1,I(V('i'),'Dãy')),I(V('i'),'YY')],C('i',-1)]],['go',0,-80],['up']]
],
gestures:[T([P(-70,-45,'Vùng cánh'),P(-70,-45,'Vùng cánh'),P(-140,5,'Vùng cánh'),P(-80,55,'Vùng cánh'),H(3)],{Đã:3,Khép:1,list:'-70,-140,-80',lines:8,maxX:140,x:0,y:-80}),T([P(-60,-40,'Vùng cánh'),P(-100,20,'Vùng cánh'),H(3)],{Đã:2,Khép:0,lines:2,x:-100,y:20}),T([P(-90,-45,'Vùng cánh'),P(-120,15,'Vùng cánh'),P(-40,50,'Vùng cánh'),H(3)],{Đã:3,Khép:1,lines:8,maxX:120,list:'-90,-120,-40',x:0,y:-80}),T([P(-90,-45,'Vùng cánh'),P(-120,15,'Vùng cánh'),H(4)],{Đã:0,Khép:0,lines:0,list:''})],
bug:s=>bad(s,r=>r[0]==='go'&&r[1]?.[0]==='×'&&r[1]?.[1]===-1,['go',I(V('i'),'Dãy'),I(V('i'),'YY')]),criteria:['Bấm 3 điểm trái và lưu x/y thật','Đọc điểm từ cuối về đầu, đổi dấu x','Hai cánh đối xứng và khép đường, xóa được','Hai cánh cùng bên · không đổi dấu x','Bỏ nhân -1 khi vẽ cánh phải.'],hint:'Cánh nhiều đỉnh:Thử 4 điểm và đọc ngược 4 lần.',printCompact:true
},
{
id:'S192',bg:'lop-hoc',positions:[[-60,60],[-185,-125],[185,-125],[0,0],[-65,-125],[65,-125]],sizes:[11,26,24,100,100,100],layers:[5,3,3,1,3,3],pen:true,vars:['Hàng','Cột','Ô','r','c'],hiddenVars:['r','c'],varPositions:{Hàng:[6,6],Cột:[145,6],Ô:[285,6]},guide:'Chọn 2/3/4 hàng và 2/3/4 cột bằng hai thẻ. Bấm Rô-bốt để Bút tô riêng giao: hàng từ trên xuống, cột từ trái sang. Đường viền hai dải có màu khác nhau, mỗi ô giao có một nét dày. Thẻ số xóa.',
scripts:[
[4,['flag'],S('Hàng',2),['wear','Một']],[5,['flag'],S('Cột',2),['wear','Một']],
[4,['click'],S('Hàng',A(2,mod(M(V('Hàng'),1),3))),['nextCostume']],
[5,['click'],S('Cột',A(2,mod(M(V('Cột'),1),3))),['nextCostume']],
[2,['flag'],['send','Xóa']],[2,['click'],['send','Xóa']],
[1,['click'],['send','Tô']],
[0,['receive','Xóa'],['clear'],['up'],['go',-60,60],S('Ô',0)],
[0,['receive','Tô'],['clear'],['up'],S('Ô',0),S('r',1),['penColor','#2c9d87'],['width',30],['repeat',V('Hàng'),[S('c',1),['repeat',V('Cột'),[['go',M(-64,X(-40,M(V('c'),1))),M(60,X(40,M(V('r'),1)))],['down'],['dx',8],['up'],C('Ô',1),C('c',1)]],C('r',1)]],['width',3],['penColor','#2771bd'],['go',-80,M(80,X(40,V('Hàng')))],['down'],['x',80],['up'],['penColor','#be7a2d'],['go',A(-80,X(40,V('Cột'))),80],['down'],['sety',-80],['up']]
],
gestures:[T([H(4),H(5),H(5),H(1),D(.7)],{Hàng:3,Cột:4,Ô:12,lines:14,penLength:416}),T([H(1),D(.7)],{Hàng:2,Cột:2,Ô:4,lines:6,penLength:352}),T([H(4),H(4),H(1),D(.7)],{Hàng:4,Cột:2,Ô:8,lines:10,penLength:384}),T([H(1),D(.7),H(2),D(.3)],{Ô:0,lines:0,penLength:0})],
bug:s=>{const p=findPath(s,r=>r[0]==='repeat'&&r[1]?.[1]==='Cột');return {path:p,kind:'variable',wrong:['repeat',V('Hàng'),p.reduce((a,i)=>a[i],s)[2]]}},criteria:['Chọn số hàng/cột độc lập','Lặp lồng, tô mỗi ô giao đúng một nét','Đếm số ô bằng tích và vẽ hai ranh giới','Tô vuông · lặp Cột theo Hàng','Thay số lần lặp trong bằng Hàng.'],hint:'Lưới 5×5:Thêm hàng và cột thứ năm, thử 3×5.',printCompact:true
},
{
id:'S198',bg:'san-truong',positions:[[-170,115],[-165,-125],[0,0],[10,-150],[165,-125]],sizes:[11,26,100,100,100],layers:[5,4,1,4,4],pen:true,vars:['Chế độ','Ô chọn','Hàng','Cột','GX','GY','Đã xây','Đã nối','Thiếu','i'],hiddenVars:['Hàng','Cột','GX','GY','i'],lists:{Dãy:[],Đường:[],Còn:[]},visibleLists:{Còn:[6,85,94,100]},varPositions:{'Chế độ':[6,6],'Ô chọn':[175,6],'Đã xây':[6,34],'Đã nối':[175,34],Thiếu:[315,34]},guide:'Bấm thẻ XÂY/NỐI đổi chế độ. Chạm ô trong lưới 3×3: Xây ô mới (không trùng), Nối chỉ khi đã xây và chưa nối. Đường đi từ cửa bên phải qua hành lang ô rồi xuống lối chung y=-120. Danh sách Còn cập nhật theo từng thao tác. Bấm Bạn nhỏ đọc số ô còn thiếu, thẻ Xóa làm mới.',
scripts:[
[3,['flag'],S('Chế độ','Xây'),['wear','Một'],['send','Xóa']],
[3,['click'],['nextCostume'],['either',E(V('Chế độ'),'Xây'),[S('Chế độ','Nối')],[S('Chế độ','Xây')]]],
[4,['click'],['send','Xóa']],
[0,['receive','Xóa'],['clear'],['up'],['wipe','Dãy'],['wipe','Đường'],['wipe','Còn'],S('Đã xây',0),S('Đã nối',0),S('Thiếu',0),S('Ô chọn',0),['go',-150,-120],['penColor','#687d89'],['width',4],['down'],['x',150],['up'],['go',-170,115]],
[1,['click'],['send','Cập nhật Còn'],['say',J('Thiếu: ',['length','Còn'])]],
[2,['click'],S('Cột',A(2,['round',['/', ['mx'],90]])),S('Hàng',M(2,['round',['/', ['my'],70]])),['if',G(V('Cột'),3),[S('Cột',3)]],['if',L(V('Hàng'),1),[S('Hàng',1)]],S('Ô chọn',A(X(3,M(V('Hàng'),1)),V('Cột'))),S('GX',X(90,M(V('Cột'),2))),S('GY',X(70,M(2,V('Hàng')))),['either',E(V('Chế độ'),'Xây'),[['if',not(['contains',V('Ô chọn'),'Dãy']),[['push',V('Ô chọn'),'Dãy'],C('Đã xây',1),C('Thiếu',1),['send','Nhà']]]],[['if',and(['contains',V('Ô chọn'),'Dãy'],not(['contains',V('Ô chọn'),'Đường'])),[['push',V('Ô chọn'),'Đường'],C('Đã nối',1),C('Thiếu',-1),['send','Lối']]]]],['send','Cập nhật Còn']],
[0,['receive','Nhà'],['up'],['go',M(V('GX'),20),M(V('GY'),20)],['penColor','#267c70'],['width',4],['down'],['dx',40],['dy',40],['dx',-40],['dy',-40],['up'],['go',-170,115]],
[0,['receive','Lối'],['up'],['go',A(V('GX'),20),V('GY')],['penColor','#d48d39'],['width',4],['down'],['dx',15],['sety',-120],['up'],['go',-170,115]],
[1,['receive','Cập nhật Còn'],['wipe','Còn'],S('i',1),['repeat',['length','Dãy'],[['if',not(['contains',I(V('i'),'Dãy'),'Đường']),[['push',I(V('i'),'Dãy'),'Còn']]],C('i',1)]]]
],
gestures:[T([P(-90,70,'Lưới khu'),P(0,0,'Lưới khu'),P(-90,70,'Lưới khu'),H(3),P(-90,70,'Lưới khu'),H(1)],{'Đã xây':2,'Đã nối':1,Thiếu:1,list:'1,5',roadList:'1',missingList:'5',lines:11,penLength:825,say:'Thiếu: 1'}),T([H(3),P(90,-70,'Lưới khu'),H(1)],{'Đã xây':0,'Đã nối':0,Thiếu:0,lines:1,penLength:300,roadList:'',say:'Thiếu: 0'}),T([P(90,-70,'Lưới khu'),H(3),P(90,-70,'Lưới khu'),P(90,-70,'Lưới khu')],{'Đã xây':1,'Đã nối':1,Thiếu:0,list:'9',roadList:'9',missingList:'',lines:7,penLength:525}),T([P(0,0,'Lưới khu'),P(90,70,'Lưới khu'),H(4)],{'Đã xây':0,'Đã nối':0,Thiếu:0,lines:1,list:'',roadList:''})],
bug:s=>{const p=findPath(s,r=>r[0]==='if'&&r[1]?.[0]==='not'&&r[1][1]?.[0]==='contains'&&r[1][1]?.[2]==='Dãy');return {path:p,kind:'condition',wrong:['if',E(1,1),p.reduce((a,i)=>a[i],s)[2]]}},criteria:['Chạm đúng ô, mã theo hàng/cột, chặn xây trùng','Chỉ nối ô đã xây, mỗi cổng một lối','Liệt kê thiếu đường; giữ đường chung và xóa được','Xây trùng · bỏ điều kiện danh sách','Thay điều kiện chưa có trong Dãy bằng luôn đúng.'],hint:'Lưới lớn:Thêm hàng và lối chung, cập nhật cách tính mã.',printCompact:true,printBreak:{5:8},printSplit:6
}
];
};
