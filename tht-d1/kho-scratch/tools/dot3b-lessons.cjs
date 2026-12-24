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
,
{
id:'S114',bg:'ao-sen',positions:[[145,-110],[155,120],[-105,-60]],sizes:[26,25,76],vars:['Mức'],guide:'Ba lá nằm ở độ cao -60, 0 và 60. Bấm một lá; Ếch đọc mức cao 1, 2 hoặc 3 tính từ vị trí lá. Không cần loa; không bấm Ếch để đổi mức.',
scripts:[
[2,['flag'],['go',-105,-60],['clone','_myself_'],['go',0,0],['clone','_myself_'],['go',105,60]],
[2,['click'],S('Mức',A(2,['/',['height'],60])),['send','Đọc']],
[0,['receive','Đọc'],['say',V('Mức')]]
],
gestures:[T([P(-105,-60,'Lá sen')],{Mức:1,say:'1',leafCount:3}),T([P(0,0,'Lá sen')],{Mức:2,say:'2',leafCount:3}),T([P(105,60,'Lá sen'),P(0,0,'Lá sen')],{Mức:2,say:'2',leafCount:3})],
bug:s=>bad(s,r=>r[0]==='/'&&r[2]===60,['/',['height'],30]),criteria:['Ba lá có ba độ cao và nhận bấm độc lập','Tính mức 1,2,3 từ y thật của lá','Ếch nói đúng mức vừa chọn bằng chữ số','Nốt trên lá · sai đơn vị','Chia 30 thay vì 60 làm sai mức.'],hint:'Độ cao khác:Đổi khoảng cách lá thành 50 và mẫu số 50.'
},
{
id:'S120',bg:'phong-nhac',positions:[[-135,-10],[135,-15]],sizes:[38,35],vars:['Ô im','Ô','Chọn'],hiddenVars:['Chọn'],lists:{Dãy:[]},visibleLists:{Dãy:[180,8,125,155]},
guide:'Bấm Nốt nhạc để đổi ô trống 1..4. Bấm Bạn nhỏ phát bốn tín hiệu hình đều nhau, mỗi ô dài 0,6 giây; ô im vẫn chờ đủ 0,6 giây, không hiện dấu sáng. Dãy ghi dấu ô theo thứ tự. Không cần loa.',
scripts:[
[0,['flag'],S('Ô im',1),S('Ô',0),['wipe','Dãy']],
[0,['click'],S('Ô im',A(1,['mod',V('Ô im'),4]))],
[1,['click'],S('Chọn',V('Ô im')),S('Ô',0),['wipe','Dãy'],['repeat',4,[C('Ô',1),['either',E(V('Ô'),V('Chọn')),[['push','—','Dãy'],['say','']],[['push','■','Dãy'],['say','Sáng']]],['wait',0.6]]],['say','Xong']]
],
gestures:[T([H(0),H(1),D(3)],{'Ô im':2,Ô:4,list:'■,—,■,■',say:'Xong'}),T([H(1),D(3)],{'Ô im':1,Ô:4,list:'—,■,■,■'}),T([H(0),H(0),H(0),H(1),D(3)],{'Ô im':4,Ô:4,list:'■,■,■,—'}),T([H(0),D(.3)],{'Ô im':2,Ô:0,list:''})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Ô',E(V('Ô'),1),'condition'),criteria:['Chọn ô im 1..4, chụp lựa chọn lúc bắt đầu','Mỗi ô vẫn có thời gian chờ như nhau, cả ô im','Dãy bốn ô thể hiện chính xác khoảng trống','Khoảng lặng · cố định ô im','Luôn bỏ trống ô 1, thử chọn ô 2.'],hint:'Thêm ô:Đổi bốn ô thành năm, vẫn giữ thời lượng mỗi ô.'
},
{
id:'S127',bg:'lop-hoc',positions:[[-165,-95],[155,-100],[0,-115],[-125,10]],sizes:[28,25,27,85],vars:['Lượt','A','B','Chọn','Báo'],hiddenVars:['Chọn','A','B'],lists:{Mức:[2,2,3],Dài:[1,2,1],Dãy:[]},visibleLists:{Dãy:[183,0,117,96]},
guide:'Ba thẻ A, B, C: A mức 2 dài 1 ô, B mức 2 dài 2 ô, C mức 3 dài 1 ô. Bấm hai thẻ khác nhau, Bạn nhỏ chỉ ghép nếu cùng Mức, không xét độ dài. Bấm Thẻ số để làm lại; sau một cặp, bấm thêm thẻ sẽ bắt đầu cặp mới. Không cần loa.',
scripts:[
[2,['flag'],S('Lượt',0),S('Báo','Chọn 2'),['wipe','Dãy']],
[2,['click'],S('Lượt',0),S('Báo','Chọn lại'),['wipe','Dãy']],
[3,['flag'],['go' ,-125,10],['wear','Một'],['clone','_myself_'],['go',0,10],['wear','Hai'],['clone','_myself_'],['go',125,10],['wear','Ba']],
[3,['click'],S('Chọn',A(2,['round',['/',['pos'],125]])),['either',['not',E(V('Lượt'),1)],[['wipe','Dãy'],S('A',V('Chọn')),S('Lượt',1),['push',V('A'),'Dãy']],[['if',['not',E(V('Chọn'),V('A'))],[S('B',V('Chọn')),S('Lượt',2),['push',V('B'),'Dãy'],['either',E(I(V('A'),'Mức'),I(V('B'),'Mức')),[S('Báo','Cùng mức')],[S('Báo','Khác mức')]],['send','Báo']]]]]],
[1,['receive','Báo'],['say',V('Báo')]]
],
gestures:[T([P(-125,10,'Bộ thẻ mức'),P(0,10,'Bộ thẻ mức')],{A:1,B:2,Lượt:2,Báo:'Cùng mức',list:'1,2'}),T([P(-125,10,'Bộ thẻ mức'),P(125,10,'Bộ thẻ mức')],{A:1,B:3,Lượt:2,Báo:'Khác mức',list:'1,3'}),T([P(0,10,'Bộ thẻ mức'),P(0,10,'Bộ thẻ mức')],{A:2,Lượt:1,list:'2'}),T([P(0,10,'Bộ thẻ mức'),P(-125,10,'Bộ thẻ mức'),H(2)],{Lượt:0,Báo:'Chọn lại',list:''})],
bug:s=>bad(s,r=>r[0]==='='&&Array.isArray(r[1])&&r[1][0]==='item',E(I(V('A'),'Dài'),I(V('B'),'Dài')),'condition'),
criteria:['Ba thẻ có mức/độ dài khác nhau, bấm từng thẻ','Chọn hai thẻ khác nhau, so giá trị Mức từ danh sách','A-B cùng mức dù dài khác, A-C khác mức dù dài bằng','Cặp song sinh · so nhầm độ dài','So danh sách Dài thay vì Mức.'],hint:'Thêm cặp:Thêm thẻ D mức 3 dài 2 ô và thử C-D.',printCompact:true
},
{
id:'S128',bg:'san-truong',positions:[[-160,55],[-160,-60],[160,0]],sizes:[28,28,70],vars:['Trước','Sau'],lists:{Khoảng:[40,80,40]},
guide:'Bấm Bạn nhỏ dẫn đầu (hoặc Trống). Hàng trên đi theo ba khoảng 40, 80, 40; mỗi ô chờ 1,2 giây. Nốt nhạc hàng sau bắt đầu muộn đúng một ô, dùng cùng danh sách khoảng. Xem hai biến Trước và Sau. Không cần loa.',
scripts:[
[0,['flag'],['go',-160,55],S('Trước',0)],
[1,['flag'],['go',-160,-60],S('Sau',0)],
[0,['click'],['send','Đi']],
[2,['click'],['send','Đi']],
[0,['receive','Đi'],['go',-160,55],S('Trước',0),['repeat',3,[C('Trước',1),['dx',I(V('Trước'),'Khoảng')],['wait',1.2]]]],
[1,['receive','Đi'],['go',-160,-60],S('Sau',0),['wait',1.2],['repeat',3,[C('Sau',1),['dx',I(V('Sau'),'Khoảng')],['wait',1.2]]]]
],
gestures:[T([H(0),D(.25)],{Trước:1,Sau:0,x:-120,other:-160}),T([H(2),D(1.45)],{Trước:2,Sau:1,x:-40,other:-120}),T([H(0),D(4.8)],{Trước:3,Sau:3,x:0,other:0}),T([D(.4)],{Trước:0,Sau:0,x:-160,other:-160})],
bug:s=>({path:[5,4],kind:'variable',wrong:['wait',0]}),criteria:['Hai hàng dùng chung dãy bước, bắt đầu theo tín hiệu','Hàng sau trễ một ô thật, không chạy đồng loạt','Hai hàng tới cùng cột sau ba nhịp, khác thời điểm','Nhịp diễu hành · mất độ trễ','Bỏ đợi 1,2 giây đầu ở hàng sau.'],hint:'Dãy khác:Thay 40,80,40 bằng 50,60,50.',printCompact:true
},
{
id:'S129',bg:'khu-vuon',positions:[[-145,60],[-145,-60],[135,0]],sizes:[28,27,80],vars:['Ong vào','Bướm vào','Lớp'],hiddenVars:['Ong vào','Bướm vào'],pen:true,
guide:'Giữ và kéo Ong, Bướm từ bên trái sang vườn hoa phía phải đường dọc (x>0). Mỗi bạn ở vườn thêm một lớp tín hiệu hình; kéo một bạn ra thì bỏ lớp của bạn ấy. Thả ở đúng vị trí, không đếm hai lần. Khi cả hai rời, Lớp=0. Không cần loa.',
scripts:[
[0,['flag'],['go',-145,60],S('Ong vào',0),S('Lớp',0)],
[1,['flag'],['go',-145,-60],S('Bướm vào',0)],
[0,['click'],['until',['not',['pressed']],[['goMouse','_mouse_']]],['either',G(['pos'],0),[S('Ong vào',1)],[S('Ong vào',0)]],['send','Đếm']],
[1,['click'],['until',['not',['pressed']],[['goMouse','_mouse_']]],['either',G(['pos'],0),[S('Bướm vào',1)],[S('Bướm vào',0)]],['send','Đếm']],
[2,['receive','Đếm'],S('Lớp',A(V('Ong vào'),V('Bướm vào'))),['either',G(V('Lớp'),0),[['wear','Hai']],[['wear','Một']]]],
[2,['flag'],['clear'],['go',0,-150],['down'],['go',0,150],['up'],['go',135,0],['wear','Một']]
],
gestures:[T([{drag:[[-145,60],[-70,60],[60,60],[120,60]],startActor:0}],{'Ong vào':1,'Bướm vào':0,Lớp:1,x:120,thirdWear:2}),T([{drag:[[-145,60],[-70,60],[120,60]],startActor:0},{drag:[[-145,-60],[-60,-60],[120,-60]],startActor:1}],{'Ong vào':1,'Bướm vào':1,Lớp:2,other:120,thirdWear:2}),T([{drag:[[-145,60],[-50,60],[120,60]],startActor:0},{drag:[[120,60],[0,60],[-145,60]],startActor:0}],{Lớp:0,x:-145,thirdWear:1}),T([{drag:[[-145,-60],[-80,-60],[100,-60]],startActor:1}],{Lớp:1,'Bướm vào':1,other:100})],
bug:s=>bad(s,r=>r[0]==='>'&&Array.isArray(r[1])&&r[1][0]==='pos',L(['pos'],0),'condition'),
criteria:['Kéo hai bạn độc lập, đếm theo vị trí thả thật','Mỗi bạn chỉ đóng góp một lớp, kéo ra giảm đúng','Hoa đổi dáng khi có bạn; Lớp=0 lúc cả hai rời','Bầy ong · xét sai phía','Đảo >0 thành <0 ở Ong.'],hint:'Vườn hẹp:Đổi ngưỡng x>0 thành x>50.'
},
{
id:'S164',bg:'duong-pho',positions:[[-55,-100],[-165,-115],[155,0]],sizes:[15,28,28],vars:[],pen:true,
guide:'Bấm Xe: Bút kẻ làn đứng đầu từ x=-55,y=-100 đến y=100. Nhấc bút, dịch ngang về x=55 và kẻ làn thứ hai từ trên xuống. Không có nét nối ngang. Bấm lại để vẽ lại, cờ xanh xóa.',
scripts:[
[0,['flag'],['clear']],
[1,['click'],['send','Kẻ']],
[0,['receive','Kẻ'],['clear'],['up'],['go',-55,-100],['down'],['go',-55,100],['up'],['go',55,100],['down'],['go',55,-100],['up']]
],
gestures:[T([H(1)],{x:55,y:-100,lines:2,penLength:400,minY:-100,maxY:100,maxX:55}),T([D(.5)],{lines:0}),T([H(1),H(1)],{x:55,y:-100,lines:2,penLength:400})],
bug:s=>({path:[2,7],kind:'variable',wrong:['down']}),criteria:['Bấm Xe bắt đầu vẽ; cờ xanh xóa','Nhấc bút trước khi chuyển ngang','Hai làn thẳng dài 200, không có nét nối','Hai làn · quên nhấc bút','Đặt bút khi chuyển ngang, phát sinh nét nối.'],hint:'Làn rộng:Đổi hai x thành -70 và 70.'
},
{
id:'S177',bg:'bang-lop-hoc',positions:[[-80,80],[-170,-115],[165,-110]],sizes:[14,30,48],vars:['Số ô','Bước','i'],hiddenVars:['i'],pen:true,
guide:'Bấm Rô-bốt chọn 2, 3 hoặc 4 ô mỗi cạnh. Bấm Trường học để Bút vẽ khung vuông 160, sau đó chia đều theo cả ngang và dọc bằng Bước=160/Số ô. Cờ xanh xóa nét.',
scripts:[
[0,['flag'],S('Số ô',2),S('Bước',80),['up'],['clear']],
[1,['click'],S('Số ô',A(2,['mod',M(V('Số ô'),1),3]))],
[2,['click'],['send','Vẽ']],
[0,['receive','Vẽ'],['clear'],['up'],['go',-80,80],['dir',90],['width',3],['down'],['repeat',4,[['move',160],['turn',90]]],['up'],S('Bước',['/',160,V('Số ô')]),S('i',0),['repeat',M(V('Số ô'),1),[C('i',1),['go',A(-80,X(V('i'),V('Bước'))),80],['down'],['go',['pos'],-80],['up'],['go',-80,M(80,X(V('i'),V('Bước')))],['down'],['go',80,['height']],['up']]]]
],
gestures:[T([H(1),H(2),D(1)],{'Số ô':3,Bước:53.333333,lines:8,penLength:1280,x:80,y:-26.66667}),T([H(2),D(1)],{'Số ô':2,Bước:80,lines:6,penLength:960,x:80,y:0}),T([H(1),H(1),H(2),D(1)],{'Số ô':4,Bước:40,lines:10,penLength:1600,x:80,y:-40})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Bước'&&Array.isArray(r[2]),S('Bước',80)),criteria:['Chọn 2/3/4 ô mỗi cạnh','Vẽ khung vuông, tính bước theo số ô','Đường ngang dọc chia đều, không nối thừa','Cửa sổ · cố định bước 80','Dùng bước 80 với 3/4 ô sẽ không chia đều.'],hint:'Khung lớn:Thử cạnh 200 và điều chỉnh tọa độ.',printCompact:true
},
{
id:'S178',bg:'khu-vuon',positions:[[0,0],[-168,-105],[0,0]],sizes:[12,28,25],layers:[1,3,4],vars:['Cạnh','Dài','Đã vẽ'],pen:true,
guide:'Bấm Ong chọn 4, 6 hoặc 8 đoạn. Bấm nhụy Hoa tại tâm (0,0): Bút bắt đầu đúng nhụy, đi 10 bước, quay 90°, tăng độ dài thêm 10 ở mỗi đoạn. Cờ xanh xóa đường xoáy.',
scripts:[
[0,['flag'],S('Cạnh',4),S('Dài',10),S('Đã vẽ',0),['up'],['clear']],
[1,['click'],S('Cạnh',A(4,['mod',M(V('Cạnh'),2),6]))],
[2,['click'],['send','Xoáy']],
[0,['receive','Xoáy'],['clear'],['up'],['go',0,0],['dir',90],S('Dài',10),S('Đã vẽ',0),['width',3],['down'],['repeat',V('Cạnh'),[['move',V('Dài')],['turn',90],C('Dài',10),C('Đã vẽ',1)]],['up']]
],
gestures:[T([H(2),D(1)],{Cạnh:4,'Đã vẽ':4,Dài:50,lines:4,penLength:100,x:-20,y:20}),T([H(1),H(2),D(1)],{Cạnh:6,'Đã vẽ':6,Dài:70,lines:6,penLength:210,x:30,y:-40}),T([H(1),H(1),H(2),D(1)],{Cạnh:8,'Đã vẽ':8,Dài:90,lines:8,penLength:360,x:-40,y:40})],
bug:s=>bad(s,r=>r[0]==='add'&&r[1]==='Dài',C('Dài',0)),criteria:['Chọn số đoạn xoáy 4/6/8','Độ dài mỗi đoạn thực tăng 10, góc cố định 90','Nét tỏa dần, số đoạn và tổng độ dài đúng','Hoa xoáy · không tăng cạnh','Đổi tăng Dài 10 thành 0; đường khép chồng.'],hint:'Góc mới:Thử quay 60° để so hình xoáy.',printCompact:true
},
{
id:'S186',bg:'khu-vuon',positions:[[0,0],[-165,-110],[0,125],[165,-110]],sizes:[12,28,25,58],vars:['Bông','Góc','Tâm','X','Y'],hiddenVars:['Góc','X','Y'],pen:true,
guide:'Bấm Thẻ số chọn 3,4,5 hoặc 6 bông. Bấm Hoa vẽ vòng hoa: tính góc mỗi tâm, đặt tâm trên đường tròn bán kính 70, vẽ 4 cánh hình thoi cạnh 14, góc 60°/120° quanh mỗi tâm; nhấc bút trước khi dời tâm. Bướm báo số bông. Cờ xanh xóa.',
scripts:[
[0,['flag'],S('Bông',3),S('Tâm',0),['up'],['clear']],
[2,['click'],S('Bông',A(3,['mod',M(V('Bông'),2),4]))],
[3,['click'],['send','Vòng hoa']],
[0,['receive','Vòng hoa'],['clear'],['up'],S('Góc',0),S('Tâm',0),['width',3],['repeat',V('Bông'),[S('X',X(70,['math','sin',V('Góc')])),S('Y',X(70,['math','cos',V('Góc')])),['go',V('X'),V('Y')],['dir',90],['down'],['repeat',4,[['repeat',2,[['move',14],['turn',60],['move',14],['turn',120]]],['turn',90]]],['up'],C('Tâm',1),C('Góc',['/',360,V('Bông')])]],['send','Xong']],
[1,['receive','Xong'],['say',J('Bông: ',V('Tâm'))]]
],
gestures:[T([H(3),D(4.5)],{Bông:3,Tâm:3,lines:48,penLength:672,x:-60.62178,y:-35,say:'Bông: 3'}),T([H(2),H(3),D(4.5)],{Bông:4,Tâm:4,lines:64,penLength:896,x:-70,y:0,say:'Bông: 4'}),T([H(2),H(2),H(2),H(3),D(4.5)],{Bông:6,Tâm:6,lines:96,penLength:1344,x:-60.62178,y:35,say:'Bông: 6'})],
bug:s=>bad(s,r=>r[0]==='add'&&r[1]==='Góc',C('Góc',0)),criteria:['Chọn 3–6 bông, góc mỗi tâm = 360/Bông','Tính tâm bằng sin/cos bán kính 70, không nối tâm','Mỗi tâm vẽ 4 cánh, đủ 4×4 nét/bông; bông không trùng tâm','Vòng hoa · không tăng góc','Đặt bước Góc=0, các bông chồng một tâm.'],hint:'Vòng rộng:Thay bán kính 70 bằng 85.',printCompact:true
},
{
id:'S187',bg:'san-truong',positions:[[-140,-100],[-165,-130],[-190,95],[20,-125]],sizes:[12,26,30,75],vars:['Gió','i'],hiddenVars:['i'],pen:true,
guide:'Kéo Mốc vàng theo hàng dưới từ x=20 đến 180; Gió bằng (x-20)/2. Khi thả, Bút vẽ cột đứng y nguyên, hai mép cờ qua 5 mốc cách nhau 60; mỗi mốc uốn theo cùng giá trị sin. Hai mép cách nhau 60. Bấm Bạn nhỏ vẽ lại; cờ xanh đặt lại.',
scripts:[
[0,['flag'],S('Gió',0),['send','Vẽ']],
[3,['flag'],['go',20,-125]],
[3,['click'],['until',['not',['pressed']],[['x',['mx']]]],['if',L(['pos'],20),[['x',20]]],['if',G(['pos'],180),[['x',180]]],S('Gió',['/',M(['pos'],20),2]),['send','Vẽ']],
[1,['click'],['send','Vẽ']],
[0,['receive','Vẽ'],['clear'],['up'],['go',-140,-100],['width',3],['down'],['go',-140,70],S('i',0),['repeat',4,[C('i',1),['go',A(-140,X(60,V('i'))),A(70,X(V('Gió'),['math','sin',X(90,V('i'))]))]]],['go',100,10],['repeat',4,[C('i',-1),['go',A(-140,X(60,V('i'))),A(10,X(V('Gió'),['math','sin',X(90,V('i'))]))]]],['go',-140,70],['up']]
],
gestures:[T([D(1),{drag:[[20,-125],[60,-125],[100,-125]],startActor:3},D(1.2)],{Gió:40,lines:11,maxY:110,minY:-100,maxX:100,x:-140,y:70,penLength:290+8*Math.hypot(60,40)}),T([D(1),{drag:[[20,-125],[60,-125]],startActor:3},D(1.2)],{Gió:20,lines:11,maxY:90,minY:-100,penLength:290+8*Math.hypot(60,20)}),T([D(1),H(1),D(1.2)],{Gió:0,lines:11,maxY:70,minY:-100,penLength:770}),T([D(1),{drag:[[20,-125],[-20,-125]],startActor:3},D(1.2)],{Gió:0,lines:11,maxY:70})],
bug:s=>bad(s,r=>r[0]==='go'&&Array.isArray(r[2])&&r[2][0]==='+'&&r[2][1]===10,['go',A(-140,X(60,V('i'))),10]),criteria:['Kéo gió thật, tính biên độ và giới hạn 0..80','Cột không đổi, hai mép cùng uốn qua mốc cách 60','Viền khép, hai mép giữ khoảng cách; thử nhiều mức gió','Cờ trong gió · mép dưới không uốn','Bỏ biên độ ở mép dưới tạo hai mép không song song.'],hint:'Mốc dày hơn:Thử 8 đoạn cách 30 và góc sin 45°.',printCompact:true
}
]};
