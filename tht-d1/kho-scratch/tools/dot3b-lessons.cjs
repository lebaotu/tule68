module.exports=({V,E,L,G,A,M,X,abs,J,S,C,I,H,T,D,P,findPath})=>{
const bad=(s,p,w,kind='variable')=>({path:findPath(s,p),kind,wrong:w});
const or=(a,b)=>['hoặc',a,b], not=a=>['not',a];
return [
{
id:'S014',bg:'duong-pho',positions:[[-160,-45],[-120,95],[120,-45],[0,-130]],sizes:[31,28,70,75],vars:['Còn'],guide:'Giữ nút Chạy: cứ mỗi nhịp xe tiến 20 bước. Thả là dừng ngay. Trạm tại x=120, xe từ x=-160; giữ tiếp từng đoạn, không vượt trạm. Biến Còn báo khoảng đường thiếu.',
scripts:[
[0,['flag'],['go',-160,-45],S('Còn',280)],
[3,['click'],['until',or(not(['pressed']),E(V('Còn'),0)),[C('Còn',-20),['send','Tiến'],['wait',0.3]]]],
[0,['receive','Tiến'],['dx',20]]
],
gestures:[T([{hold:{x:0,y:-130,actor:3,until:{Còn:220}}},D(.5)],{Còn:220,x:-100}),T([D(.8)],{Còn:280,x:-160}),T([{hold:{x:0,y:-130,actor:3,until:{Còn:240}}},D(.5),{hold:{x:0,y:-130,actor:3,until:{Còn:180}}},D(.5)],{Còn:180,x:-60}),T([{hold:{x:0,y:-130,actor:3,until:{Còn:0}}},D(.5)],{Còn:0,x:120})],
bug:s=>bad(s,r=>r[0]==='dx',['dx',10]),criteria:['Xe đi từng bước khi giữ nút','Thả chuột không tiến thêm; giữ lại tiếp tục','Biến Còn giảm đúng, dừng trước khi vượt trạm','Đỗ sát trạm · sai bước','Thay 20 bằng 10 ở xe. Đối chiếu Còn và vị trí thật.'],hint:'Đổi cự ly: Dùng bước 10 và đổi số giảm tương ứng.'
},
{
id:'S015',bg:'bien-dao',positions:[[-135,-75],[150,105],[10,0]],sizes:[29,25,85],vars:[],
guide:'Giữ và kéo Phao đến chỗ mới. Thả chuột, Thuyền đi ngang đến cùng cột rồi lướt dọc đến phao. Không kéo cá. Cờ xanh thử lại.',
scripts:[
[0,['flag'],['go',-135,-75]],
[2,['flag'],['go',10,0]],
[2,['click'],['until',not(['pressed']),[['goMouse','_mouse_']]],['send','Cập']],
[0,['receive','Cập'],['x',['ofX','x position','Phao']],['glideTo',0.4,'Phao']]
],
gestures:[T([{drag:[[10,0],[35,20],[60,40],[90,65]],startActor:2},D(.8)],{x:90,y:65,thirdX:90,thirdY:65}),T([{drag:[[10,0],[-20,-10],[-65,-35],[-100,-60]],startActor:2},D(.8)],{x:-100,y:-60,thirdX:-100,thirdY:-60}),T([{drag:[[10,0],[10,30],[10,70]],startActor:2},D(.8)],{x:10,y:70,thirdX:10,thirdY:70})],
bug:s=>bad(s,r=>r[0]==='glideTo',['glide',0.4,['ofX','x position','Phao'],-75]),criteria:['Phao nhận thao tác giữ kéo thật','Thuyền đi ngang đến cột phao trước','Thuyền lướt dọc và cập đúng phao ba vị trí','Đến phao · bỏ đoạn dọc','Chỉ lướt đến cột, giữ hàng y cũ.'],hint:'Đổi tốc độ:Tăng lướt dọc lên 0,8 giây.'
},
{
id:'S016',bg:'ao-sen',positions:[[-170,-100],[-150,100],[-50,0],[100,-30]],sizes:[25,22,90,90],layers:[4,3,1,2],vars:['Cao'],guide:'Lá nhỏ ở y=-30; bấm Lá sen để đổi độ cao giữa 0 và -60. Bấm Ếch ở bờ: nó chọn lá thấp hơn để nhảy lên, tâm ếch cao hơn mặt lá 16 bước. Cờ xanh đặt lại cả hai.',
scripts:[
[2,['flag'],S('Cao',0),['go',-50,0]],
[2,['click'],S('Cao',M(-60,V('Cao'))),['go',-50,V('Cao')]],
[0,['flag'],['go',-170,-100]],
[0,['click'],['either',L(V('Cao'),-30),[['go',-50,A(V('Cao'),16)]], [['go',100,-14]]]]
],
gestures:[T([H(0)],{Cao:0,x:100,y:-14}),T([H(2),H(0)],{Cao:-60,x:-50,y:-44,thirdY:-60}),T([H(2),H(2),H(0)],{Cao:0,x:100,y:-14})],
bug:s=>bad(s,r=>r[0]==='<'&&r[2]===-30,G(V('Cao'),-30),'condition'),criteria:['Lá sen đổi độ cao thật theo bấm','Ếch so sánh y hai lá rồi chọn thấp hơn','Thử cả hai vị trí và trở về bờ bằng cờ xanh','Lá gần bờ · so ngược','Đổi dấu nhỏ hơn thành lớn hơn.'],hint:'Bờ khác:Đổi y Lá nhỏ thành -20 và sửa điều kiện.'
},
{
id:'S020',bg:'dong-co',positions:[[120,0],[-120,0],[0,-115]],sizes:[32,30,65],vars:['Lượt'],upright:false,rotationStyle:'left-right',
guide:'Bấm Cờ đỉnh cho Bướm và Chim sẻ bay lùi về giữa; Bướm vẫn hướng phải, Chim sẻ vẫn hướng trái, không quay đầu. Cờ xanh đặt lại. Bấm cờ lần nữa sau khi gặp thì không chạy tiếp.',
scripts:[
[0,['flag'],['go',120,0],['dir',90],S('Lượt',0)],
[1,['flag'],['go',-120,0],['dir',-90]],
[2,['click'],['if',E(V('Lượt'),0),[S('Lượt',1),['send','Lùi']]]],
[0,['receive','Lùi'],['repeat',4,[['move',-20],['wait',.15]]]],
[1,['receive','Lùi'],['repeat',4,[['move',-20],['wait',.15]]]]
],
gestures:[T([H(2),D(1.2)],{Lượt:1,x:40,other:-40,dir:90}),T([D(.5)],{Lượt:0,x:120,other:-120,dir:90}),T([H(2),D(1.2),H(2),D(.5)],{Lượt:1,x:40,other:-40})],
bug:s=>bad(s,r=>r[0]==='move'&&r[1]===-20,['move',20]),criteria:['Hai bạn quay sẵn hai hướng đối nhau','Cùng lùi về gần giữa với bước âm, không đổi hướng','Không lùi tiếp sau khi gặp đuôi','Cánh ngược · chọn bước dương','Bướm đi về mép ngoài nếu dùng 20.'],hint:'Đổi nhịp:Thử 5 lần lùi 16 bước.'
},
{
id:'S036',bg:'bang-lop-hoc',positions:[[-100,40],[40,-100],[-185,-115],[180,-120]],sizes:[25,25,28,80],vars:['X','Y','Trục','Kéo'],hiddenVars:['Kéo'],pen:true,
guide:'Kéo Chim sẻ đến điểm bất kỳ (tránh tâm). Bướm là ảnh qua đường y=x: đổi x và y. Bấm Mốc vàng để xoay trục sang y=-x: ảnh (-y,-x). Bút vẽ đường chéo thật. Thả chuột, bấm mốc lại và kiểm hai tọa độ.',
scripts:[
[0,['flag'],S('X',-100),S('Y',40),S('Trục',1),S('Kéo',0),['go',-100,40],['send','Vẽ'],['send','Ảnh'],['loop',[['if',['pressed'],[['if',L(['distance','_mouse_'],42),[S('Kéo',1)]],['if',E(V('Kéo'),1),[['go',['mx'],['my']],S('X',['pos']),S('Y',['height']),['send','Ảnh']]]]],['if',not(['pressed']),[S('Kéo',0)]]]]],
[3,['click'],S('Trục',X(-1,V('Trục'))),['send','Vẽ'],['send','Ảnh']],
[1,['receive','Ảnh'],['go',X(V('Trục'),V('Y')),X(V('Trục'),V('X'))]],
[2,['receive','Vẽ'],['up'],['clear'],['go',-165,X(-165,V('Trục'))],['width',3],['down'],['go',165,X(165,V('Trục'))],['up'],['go',-185,-115]]
],
gestures:[T([{drag:[[-100,40],[-70,50],[-50,80]]}],{X:-50,Y:80,Trục:1,x:-50,y:80,other:80,otherY:-50,lines:1}),T([H(3)],{Trục:-1,other:-40,otherY:100,lines:1}),T([{drag:[[-100,40],[-70,10],[-50,-20]]},H(3)],{X:-50,Y:-20,Trục:-1,other:20,otherY:50,lines:1}),T([H(3),H(3)],{Trục:1,other:40,otherY:-100})],
bug:s=>bad(s,r=>r[0]==='go'&&Array.isArray(r[1])&&r[1][0]==='×'&&r[1][2]?.[1]==='Y',['go',X(V('Trục'),V('X')),X(V('Trục'),V('Y'))]),criteria:['Chim sẻ cập nhật tọa độ bằng kéo thật','Mốc đổi hệ số trục, Bút vẽ đường chéo tương ứng','Bướm đổi chỗ x/y đúng với cả hai trục','Gương nghiêng · giữ tọa độ','Không đổi x và y khiến ảnh sai.'],hint:'Thử điểm đặc biệt: Kéo chim lên đúng đường chéo; hai bạn trùng nhau.',printCompact:true
},
{
id:'S086',bg:'lop-hoc',positions:[[-140,30],[30,30],[150,-120],[0,-90]],sizes:[30,32,25,72],vars:['Trang','Đường','Kết','Báo'],lists:{Dãy:[]},visibleLists:{Dãy:[330,10,145,102]},hiddenVars:['Kết'],
guide:'Ngã 1: bấm Cú chọn Rừng, bấm Bạn nhỏ chọn Sông. Ngã 2: nếu Rừng chỉ được chọn Lá (Cú), nếu Sông chỉ được chọn Thuyền (Bạn nhỏ); hoặc bấm Sách chọn Về. Chọn sai sẽ không lật trang. Rô-bốt đọc tóm tắt cả hai quyết định.',
scripts:[
[3,['flag'],S('Trang',1),S('Đường',''),S('Kết',''),S('Báo','Ngã 1'),['wipe','Dãy'],['wear','Một']],
[0,['click'],['either',E(V('Trang'),1),[S('Đường','Rừng'),['send','Ngã 2']],[['if',E(V('Trang'),2),[['either',E(V('Đường'),'Rừng'),[S('Kết','Lá'),['send','Hết']],[S('Báo','Không thấy lá')]]]]]]],
[1,['click'],['either',E(V('Trang'),1),[S('Đường','Sông'),['send','Ngã 2']],[['if',E(V('Trang'),2),[['either',E(V('Đường'),'Sông'),[S('Kết','Thuyền'),['send','Hết']],[S('Báo','Không có thuyền')]]]]]]],
[3,['receive','Ngã 2'],S('Trang',2),['push',V('Đường'),'Dãy'],S('Báo','Ngã 2'),['wear','Hai']],
[3,['click'],['if',E(V('Trang'),2),[S('Kết','Về'),['send','Hết']]]],
[3,['receive','Hết'],S('Trang',3),['push',V('Kết'),'Dãy'],S('Báo','Trang cuối'),['send','Đọc']],
[2,['receive','Đọc'],['say',J(J(V('Đường'),' → '),V('Kết'))]]
],
gestures:[T([H(0),H(1)],{Trang:2,Đường:'Rừng',Báo:'Không có thuyền',list:'Rừng'}),T([H(1),H(0),H(1)],{Trang:3,Đường:'Sông',list:'Sông,Thuyền',say:'Sông → Thuyền'}),T([H(0),H(0)],{Trang:3,list:'Rừng,Lá',say:'Rừng → Lá'}),T([H(1),H(3)],{Trang:3,list:'Sông,Về',say:'Sông → Về'})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Đường'&&r[2]==='Sông',E(V('Đường'),'Rừng'),'condition'),criteria:['Ngã đầu lưu Rừng hoặc Sông thật','Ngã sau giới hạn Lá/Thuyền theo đường đã lưu, có lối Về','Trang cuối chứa đúng hai quyết định, không lật thêm','Bạn đọc chọn kết · cho chọn sai','Thuyền xuất hiện cả khi chọn Rừng.'],hint:'Thêm ngã:Cho lựa chọn Về dẫn đến lời kết riêng.',printCompact:true
},
{
id:'S087',bg:'san-khau-nhac',positions:[[-140,-40],[120,-40],[0,100],[0,-110]],sizes:[31,30,28,72],vars:['Dẫn','Tên','Đúng','Sai','Báo'],hiddenVars:['Tên'],lists:{Dãy:[]},visibleLists:{Dãy:[320,12,148,110]},
guide:'Bấm Mặt nạ đổi người dẫn: lúc Thỏ thì tên bí mật Thỏ=Trăng, Cáo=Sao; lúc Cáo dẫn thì đảo tên. Bấm Bạn nhỏ để gọi lần lượt Trăng/Sao (tên hiện trong Báo). Bấm nhân vật em đoán đúng vai; chỉ vai có tên khớp được nói. Đổi người dẫn và thử lại.',
scripts:[
[3,['flag'],S('Dẫn',1),S('Tên','Trăng'),S('Đúng',0),S('Sai',0),['wipe','Dãy'],S('Báo','Trăng'),['wear','Một']],
[3,['click'],S('Dẫn',M(3,V('Dẫn'))),['wear',I(V('Dẫn'),'Áo')],S('Báo',J('Gọi ',V('Tên')))],
[2,['click'],['either',E(V('Tên'),'Trăng'),[S('Tên','Sao')],[S('Tên','Trăng')]],S('Báo',J('Gọi ',V('Tên')))],
[0,['click'],['either',or(['not',or(not(E(V('Dẫn'),1)),not(E(V('Tên'),'Trăng')))],['not',or(not(E(V('Dẫn'),2)),not(E(V('Tên'),'Sao')))]),[C('Đúng',1),['push',J('Thỏ: ',V('Tên')),'Dãy'],['say',J('Thỏ là ',V('Tên'))]],[C('Sai',1),S('Báo','Chưa đúng vai')]]],
[1,['click'],['either',or(['not',or(not(E(V('Dẫn'),1)),not(E(V('Tên'),'Sao')))],['not',or(not(E(V('Dẫn'),2)),not(E(V('Tên'),'Trăng')))]),[C('Đúng',1),['push',J('Cáo: ',V('Tên')),'Dãy'],['say',J('Cáo là ',V('Tên'))]],[C('Sai',1),S('Báo','Chưa đúng vai')]]]
],lists:{Dãy:[],Áo:['Một','Hai']},
gestures:[T([H(0),H(1)],{Dẫn:1,Tên:'Trăng',Đúng:1,Sai:1,list:'Thỏ: Trăng',say:'Thỏ là Trăng'}),T([H(3),H(1)],{Dẫn:2,Tên:'Trăng',Đúng:1,list:'Cáo: Trăng'}),T([H(2),H(1),H(3),H(0)],{Dẫn:2,Tên:'Sao',Đúng:2,list:'Cáo: Sao,Thỏ: Sao'})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Dẫn'&&r[2]===1,E(V('Dẫn'),2),'condition'),criteria:['Mặt nạ thực sự đổi người dẫn và bảng tên','Chọn tên rồi nhân vật kiểm khớp vai mới nói','Lịch sử chỉ ghi lời đúng và đếm lượt sai','Vai diễn · gọi lẫn tên','Thay người dẫn 1 thành 2 ở điều kiện Thỏ.'],hint:'Đổi vai:Thêm tên bí mật thứ ba.',printCompact:true
},
{
id:'S088',bg:'duoi-bien',positions:[[-155,-70],[155,-70],[0,110],[-125,10],[0,-95]],sizes:[27,28,70,85,75],vars:['Lớp','Màu','Chọn','Sai','Báo'],hiddenVars:['Chọn'],lists:{Dãy:[]},visibleLists:{Dãy:[330,8,140,96]},
guide:'Ba lớp đá xanh, cam, tím từ trái sang phải. Phao báo màu cần tìm. Chạm đúng lớp thì lớp biến mất và hiện manh mối màu kế tiếp; chạm nhầm không mở. Khi đủ ba, kỷ vật hiện và Rùa giải thích. Cờ xanh dựng lại.',
scripts:[
[2,['flag'],S('Lớp',0),S('Màu',2),S('Sai',0),S('Báo','Cam'),['wipe','Dãy']],
[3,['flag'],['go',-125,10],['wear','Một'],['show'],['clone','_myself_'],['go',0,10],['wear','Hai'],['clone','_myself_'],['go',125,10],['wear','Ba']],
[3,['click'],S('Chọn',A(2,['round',['/',['pos'],125]])),['either',E(V('Chọn'),V('Màu')), [['hide'],C('Lớp',1),['push',V('Chọn'),'Dãy'],['either',E(V('Lớp'),1),[S('Màu',3),S('Báo','Tím')],[['either',E(V('Lớp'),2),[S('Màu',1),S('Báo','Xanh')],[S('Màu',0),S('Báo','Đã mở'),['send','Kho']]]]]],[C('Sai',1)]]],
[4,['flag'],['hide']],
[4,['receive','Kho'],['show']],
[1,['receive','Kho'],['say','Cam → tím → xanh: đủ manh mối']]
],
gestures:[T([P(0,10,'Lớp đá'),P(125,10,'Lớp đá'),P(-125,10,'Lớp đá')],{Lớp:3,Sai:0,Màu:0,list:'2,3,1',fifthVisible:1,say:'Cam → tím → xanh: đủ manh mối'}),T([P(-125,10,'Lớp đá')],{Lớp:0,Sai:1,Màu:2,fifthVisible:0}),T([P(0,10,'Lớp đá'),P(-125,10,'Lớp đá')],{Lớp:1,Sai:1,Màu:3,list:'2',fifthVisible:0})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Chọn',not(E(V('Chọn'),V('Màu'))),'condition'),criteria:['Ba lớp đá hiện khác màu và bấm riêng','Chỉ mở khi đúng manh mối; cập nhật thứ tự sau mỗi lớp','Hiện kỷ vật khi đủ 3, lưu thứ tự đúng','Bí mật đáy biển · chạm sai cũng mở','Đảo điều kiện so sánh màu.'],hint:'Đổi thứ tự: Thử tím → xanh → cam, sửa manh mối.',printCompact:true
},
{
id:'S096',bg:'duoi-bien',positions:[[-145,35],[0,90],[145,-5],[-130,-110],[175,-110]],sizes:[26,28,25,42,70],layers:[3,2,1,5,4],vars:['Kéo','Ghé','Trước','Mới','Lượt','Báo','i','Lời'],hiddenVars:['Kéo','Ghé','Trước','Mới','Lượt','Báo','i','Lời'],lists:{Dãy:[]},visibleLists:{Dãy:[330,5,145,120]},pen:true,printCompact:true,
guide:'Giữ Phao để vẽ tuyến tham quan (dùng bút). Kéo tới gần Cá, Rùa, Ếch trong cửa sổ 40 bước. Mỗi loài giới thiệu đầy đủ lần đầu, lần sau nói ngắn; đứng yên không được tính lại. Bấm Vé A in danh sách các loài từng thấy.',
scripts:[
[3,['flag'],S('Kéo',0),S('Ghé',0),S('Trước',0),S('Mới',0),S('Lượt',0),['wipe','Dãy'],['clear'],['up'],['go',-130,-110],['loop',[['either',['pressed'],[['if',L(['distance','_mouse_'],42),[S('Kéo',1)]],['if',E(V('Kéo'),1),[['down'],['go',['mx'],['my']],S('Ghé',0),['if',L(['distance','Cá'],40),[S('Ghé',1)]],['if',L(['distance','Rùa'],40),[S('Ghé',2)]],['if',L(['distance','Ếch'],40),[S('Ghé',3)]],['if',not(E(V('Ghé'),V('Trước'))),[['if',G(V('Ghé'),0),[['send','Kể']]],S('Trước',V('Ghé'))]]]]],[S('Kéo',0),['up']]]]]],
[3,['receive','Kể'],C('Lượt',1),S('Báo',I(V('Ghé'),'Loài')),['either',['contains',V('Báo'),'Dãy'],[S('Lời',J('Lại gặp ',V('Báo')))],[['push',V('Báo'),'Dãy'],C('Mới',1),S('Lời',I(V('Ghé'),'Chuyện'))]],['send','Nói']],
[0,['receive','Nói'],['either',E(V('Ghé'),1),[['say',V('Lời')]], [['say','']]]],
[1,['receive','Nói'],['either',E(V('Ghé'),2),[['say',V('Lời')]], [['say','']]]],
[2,['receive','Nói'],['either',E(V('Ghé'),3),[['say',V('Lời')]], [['say','']]]],
[4,['click'],['say',J('Vé: ',V('Mới'))]]
],lists:{Dãy:[],Loài:['Cá','Rùa','Ếch'],Chuyện:['Cá thở bằng mang','Rùa có mai cứng','Ếch sống gần nước']},
gestures:[T([{drag:[[-130,-110],[-145,-60],[-145,0],[-145,35],[-145,35]]},H(4)],{Lượt:1,Mới:1,list:'Cá',say:'Vé: 1'}),T([{drag:[[-130,-110],[-145,-50],[-145,0],[-145,35],[-95,45],[-45,80],[0,90],[50,80],[110,45],[145,-5]]},H(4)],{Lượt:3,Mới:3,list:'Cá,Rùa,Ếch',say:'Vé: 3'}),T([{drag:[[-130,-110],[-145,-50],[-145,0],[-145,35],[-145,-20],[-145,0],[-145,35]]}],{Lượt:2,Mới:1,list:'Cá',say:'Lại gặp Cá'})],
bug:s=>bad(s,r=>r[0]==='contains',not(['contains',V('Báo'),'Dãy']),'condition'),criteria:['Vẽ đường thực và nhận ra loài khi đi vào vùng','Lần đầu lưu loài, quay lại nói ngắn, không tính đứng yên','Vé in số và danh sách duy nhất theo thứ tự gặp','Thủy cung · đảo lần đầu','Đảo điều kiện danh sách chứa loài.'],hint:'Thêm loài: Thêm một điểm đến thứ tư và lời giới thiệu.'
},
{
id:'S097',bg:'nha-ga',positions:[[-145,-40],[-100,-110],[0,100],[170,-105],[0,-15]],sizes:[32,25,30,26,70],vars:['Tháng','Đến','Mùa','Chặng','Bận'],hiddenVars:['Bận'],lists:{Dãy:[]},visibleLists:{Dãy:[325,12,145,152]},guide:'Bấm Thẻ số chọn tháng xuất phát 1–12 (cờ xanh ở 1). Bấm Trạm nghỉ: thực hiện 4 chặng, mỗi chặng đến sau 3 tháng, vượt tháng 12 quay đầu năm. Xe tiến mỗi chặng; Bạn nhỏ đổi trang phục theo mùa và album lưu tháng/mùa đúng thứ tự. Rô-bốt báo tổng.',
scripts:[
[2,['flag'],S('Tháng',1),S('Đến',1),S('Chặng',0),S('Bận',0),S('Mùa',''),['wipe','Dãy']],
[2,['click'],['if',E(V('Bận'),0),[S('Tháng',A(1,['mod',V('Tháng'),12]))]]],
[1,['flag'],['go',-100,-110]],
[4,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Đến',V('Tháng')),S('Chặng',0),['wipe','Dãy'],['send','Xuất phát'],['repeat',4,[S('Đến',A(1,['mod',A(V('Đến'),2),12])),S('Mùa',I(A(1,['math','floor',['/',M(V('Đến'),1),3]]),'MùaL')),C('Chặng',1),['push',J(J(V('Đến'),' - '),V('Mùa')),'Dãy'],['send','Tới'],['wait',.35]]],S('Bận',0),['send','Hết']]]],
[1,['receive','Xuất phát'],['go',-100,-110]],
[1,['receive','Tới'],['dx',45]],
[0,['receive','Tới'],['wear',I(A(1,['mod', ['math','floor',['/',M(V('Đến'),1),3]],2]),'Áo')],['effect','color',X(60,['math','floor',['/',M(V('Đến'),1),3]])],['say',V('Mùa')]],
[3,['receive','Hết'],['say',J('Đủ ',J(V('Chặng'),' chặng'))]]
],lists:{Dãy:[],MùaL:['Xuân','Hạ','Thu','Đông'],Áo:['Một','Hai']},
gestures:[T([H(4),D(2)],{Tháng:1,Đến:1,Chặng:4,other:80,list:'4 - Hạ,7 - Thu,10 - Đông,1 - Xuân',say:'Đủ 4 chặng'}),T([H(2),H(2),H(4),D(2)],{Tháng:3,Đến:3,Chặng:4,list:'6 - Hạ,9 - Thu,12 - Đông,3 - Xuân'}),T([H(2),H(2),H(2),H(4),D(2)],{Tháng:4,Đến:4,Chặng:4,list:'7 - Thu,10 - Đông,1 - Xuân,4 - Hạ'})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Đến'&&Array.isArray(r[2])&&r[2][0]==='+',S('Đến',A(1,['mod',A(V('Đến'),1),12]))),criteria:['Thẻ đổi tháng thật, không thay giữa chặng','Bốn chặng cộng 3 tháng, quay vòng 12 và tính mùa','Xe đi và nhân vật đổi màu/áo, album đúng thứ tự','Ga bốn mùa · cộng nhầm tháng','Dùng cộng 2 tháng mỗi chặng.'],hint:'Đổi lịch:Thử mỗi chặng thêm 2 tháng, tăng số chặng.',printCompact:true
}
]};
