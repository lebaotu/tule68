module.exports=({V,E,L,G,A,M,X,abs,J,S,C,I,H,T,D,P,findPath})=>{
const bad=(s,p,w,kind='variable')=>({path:findPath(s,p),kind,wrong:w});
return [
{
id:'S013',bg:'khu-vuon',positions:[[0,0],[0,-115],[100,0]],sizes:[24,32,100],layers:[3,2,1],vars:[],upright:false,
guide:'Hoa ở bên phải. Bấm Hoa để Ong quay đúng hướng rồi tiến đến hoa. Bấm Bướm để chuyển hoa qua phía đối diện, rồi chọn Hoa lần nữa. Cờ xanh bắt đầu lại.',
scripts:[
[0,['flag'],['go',0,0]],
[1,['click'],['send','Đổi']],
[2,['receive','Đổi'],['x',X(-1,['pos'])]],
[2,['flag'],['go',100,0]],
[2,['click'],['send','Bay']],
[0,['receive','Bay'],['toward','Hoa'],['glideTo',0.4,'Hoa']]
],
gestures:[T([H(2),D(0.7)],{x:100,y:0,dir:90}),T([H(1),H(2),D(0.7)],{x:-100,y:0,dir:-90}),T([H(2),D(0.7),H(1),H(2),D(0.7)],{x:-100,dir:-90})],
bug:s=>bad(s,r=>r[0]==='toward',['dir',-90]),
criteria:['Ong quay hướng đúng trước khi di chuyển','Hoa chuyển qua trái/phải khi bấm Bướm','Ong tới đúng hoa cả hai phía và khi đổi lại','Hương đầu mùa · hướng sai','Luôn đặt hướng -90. Thử hoa bên phải.'],hint:'Đổi đích:Thay vị trí hoa từ 100 thành 80 rồi kiểm Ong có tới không.'
},
{
id:'S019',bg:'nui-rung',positions:[[-140,-75],[130,100],[0,-75]],sizes:[30,30,65],vars:['Mốc'],pen:true,
guide:'Kéo Mốc vàng sang trái/phải dọc vùng dưới. Bấm Rùa: Thỏ xuất phát từ (-140,-75), vẽ ngang tới đúng cột Mốc, quay một góc 90° rồi đi lên 80 bước. Đặt mốc khác và thử lại.',
scripts:[
[0,['flag'],S('Mốc',0),['clear']],
[2,['flag'],['go',0,-75],['loop',[['if',['pressed'],[['if',L(['my'],0),[['x',['mx']],S('Mốc',['pos'])]]]]]]],
[1,['click'],['send','Góc']],
[0,['receive','Góc'],['up'],['go',-140,-75],['clear'],['dir',90],['width',4],['down'],['go',V('Mốc'),-75],['turn',-90],['move',80],['up']]
],
gestures:[T([{drag:[[0,-75],[40,-75],[80,-75]]},H(1)],{Mốc:80,x:80,y:5,dir:0,lines:2}),T([{drag:[[0,-75],[-20,-75],[-60,-75]]},H(1)],{Mốc:-60,x:-60,y:5,lines:2}),T([H(1)],{Mốc:0,x:0,y:5,lines:2})],
bug:s=>bad(s,r=>r[0]==='turn',['turn',90]),
criteria:['Mốc nhận tọa độ kéo thật, giữ hàng y=-75','Vẽ đoạn ngang tới cột mốc, quay đúng 90°','Dừng ở y=5 cùng cột mốc, để lại góc vuông','Rẽ ở đồi · quay nhầm','Thay quay trái bằng quay phải.'],hint:'Đường cao hơn:Đổi đoạn lên từ 80 thành 100.'
},
{
id:'S026',bg:'duong-pho',positions:[[0,-120],[-155,35],[120,80]],sizes:[26,30,70],layers:[3,2,1],pen:true,vars:['Rẽ','Đến','Bận'],hiddenVars:['Bận'],
guide:'Xe tới tâm giao lộ (0,0) trước khi rẽ. Bấm Rô-bốt đổi lối trái/phải, trường đổi vị trí cổng. Bấm Xe chạy theo lối đã chọn, rẽ ngang rồi tiến lên. Cờ xanh thử lại.',
scripts:[
[0,['flag'],S('Rẽ',1),S('Đến',0),S('Bận',0),['up'],['clear'],['go',0,-120]],
[1,['click'],['if',E(V('Bận'),0),[S('Rẽ',X(-1,V('Rẽ'))),['send','Cổng']]]],
[2,['flag'],['go',120,80]],
[2,['receive','Cổng'],['x',X(120,V('Rẽ'))]],
[0,['click'],['if',E(V('Bận'),0),[S('Bận',1),['width',3],['down'],['dir',0],['glide',0.5,0,0],['dir',X(90,V('Rẽ'))],['glide',0.5,X(120,V('Rẽ')),0],['dir',0],['glide',0.5,X(120,V('Rẽ')),80],['up'],S('Đến',V('Rẽ')),['send','Đỗ']]]],
[1,['receive','Đỗ'],['say',J('Đã đỗ lối ',V('Đến'))]]
],
gestures:[T([H(0),D(2)],{Rẽ:1,Đến:1,x:120,y:80,thirdX:120}),T([H(1),H(0),D(2)],{Rẽ:-1,Đến:-1,x:-120,y:80,thirdX:-120}),T([H(1),H(1),H(0),D(2)],{Rẽ:1,Đến:1,x:120,y:80})],
bug:s=>bad(s,r=>r[0]==='glide'&&r[3]===80,['glide',0.5,X(120,V('Rẽ')),40]),
criteria:['Rô-bốt chọn cổng trái/phải trước khi xe chạy','Xe lướt tới tâm rồi đổi hướng thành ba đoạn','Cổng và xe cùng tọa độ cuối, không sửa tuyến khi đang chạy','Ngã tư · dừng non','Đổi y cuối thành 40, xe dừng trước cổng.'],hint:'Thêm đoạn đường:Đổi độ cao cổng lên 100 và cập nhật điểm dừng.',
printCompact:true
},
{
id:'S035',bg:'san-truong',positions:[[-140,-60],[0,5],[145,100],[-140,-20]],sizes:[30,30,35,70],vars:['Lượt','Bước','TX','RX','Báo'],hiddenVars:['TX','RX'],
guide:'Thỏ mang cờ từ x=-140, mỗi lần bấm chạy 35 bước về x=0. Bấm Rùa để chuyền: chỉ khi Thỏ đã tới cùng cột x=0 thì Rùa nhận. Rùa hạ xuống y=-60 để hai tâm thật sự gặp, rồi chạy tới x=140, cờ theo Rùa. Bấm Rùa sớm phải bị từ chối; cờ xanh thử lại.',
scripts:[
[0,['flag'],S('Lượt',1),S('Bước',0),S('TX',-140),S('RX',0),S('Báo','Chưa chuyền'),['go',-140,-60]],
[1,['flag'],['go',0,5]],
[3,['flag'],['go',-140,-20]],
[2,['flag'],['wear','Một']],
[0,['click'],['if',E(V('Lượt'),1),[['if',L(['pos'],0),[['dx',35],C('Bước',1),S('TX',['pos']),['send','Theo Thỏ']]]]]],
[3,['receive','Theo Thỏ'],['go',V('TX'),-20]],
[1,['click'],['either',E(V('Lượt'),1),[['either',L(abs(M(V('TX'),['pos'])),1),[['go',0,-60],S('Lượt',2),S('Báo','Đã chuyền'),['send','Theo Rùa'],['repeat',4,[['dx',35],S('RX',['pos']),['send','Theo Rùa'],['wait',0.22]]],S('Lượt',3),S('Báo','Về đích'),['send','Đích']],[S('Báo','Chưa gặp')]]],[S('Báo','Đã qua lượt')]]],
[3,['receive','Theo Rùa'],['go',V('RX'),-20]],
[2,['receive','Đích'],['wear','Hai'],['say','Về đích']]
],
gestures:[T([H(0),H(0),H(0),H(0),H(1),D(1.5)],{Bước:4,Lượt:3,Báo:'Về đích',x:0,other:140,fourthX:140}),T([H(0),H(1)],{Bước:1,Lượt:1,Báo:'Chưa gặp',x:-105,other:0,fourthX:-105}),T([H(1)],{Bước:0,Lượt:1,Báo:'Chưa gặp',other:0,fourthX:-140}),T([H(0),H(0),H(0),H(0),H(1),D(1.5),H(1)],{Lượt:3,other:140,Báo:'Đã qua lượt'})],
bug:s=>bad(s,r=>r[0]==='<'&&Array.isArray(r[1])&&r[1][0]==='math',G(abs(M(V('TX'),['pos'])),1),'condition'),
criteria:['Thỏ từng bước kéo cờ theo x thật','Chỉ chuyền khi hai bạn gặp ở x=0, từ chối lúc còn xa','Rùa chạy 4 bước và đưa cờ về đích, không chuyền lần hai','Tiếp sức · cho chuyền sớm','Đảo điều kiện khoảng cách để thấy cờ rời Thỏ sớm.'],hint:'Đổi cự ly:Thử 5 bước 28 thay vì 4 bước 35.',printCompact:true
},
{
id:'S045',bg:'khu-vuon',positions:[[-90,-100],[-5,-135],[-170,-10],[-165,-115],[-125,85]],sizes:[26,28,32,32,65],vars:['Cánh','Hướng','X','Y','Lượt','Báo','i','Bận'],hiddenVars:['Cánh','Hướng','Lượt','Báo','i','Bận'],lists:{Dãy:[]},visibleLists:{Dãy:[340,120,135,125]},pen:true,printCompact:true,
guide:'Ba hoa ở hàng trên có 1, 2, 3 cánh theo thứ tự trái sang phải. Hoa màu nhạt đi lên, hoa đỏ đi phải. Mỗi cánh là 30 bước. Bấm hoa để Ong đọc mã rồi đi thật, lưu mã và vị trí. Ong phải giữ trong vùng x=-90..90, y=-100..80; lệnh vượt biên không ghi. Bấm Bướm khi muốn đọc kết quả, cờ xanh xóa đường.',
scripts:[
[0,['flag'],S('X',-90),S('Y',-100),S('Lượt',0),S('Bận',0),S('Báo','Chọn hoa'),['wipe','Dãy'],['clear'],['up'],['go',-90,-100]],
[4,['flag'],['go',-125,85],['wear','Một'],['show'],['clone','_myself_'],['go',0,85],['wear','Hai'],['clone','_myself_'],['go',125,85],['wear','Một'],['say','3 cánh']],
[4,['start'],['say',J(A(2,['round',['/',['pos'],125]]),' cánh')]],
[4,['click'],['if',E(V('Bận'),0),[S('Cánh',A(2,['round',['/',['pos'],125]])),S('Hướng',X(90,['mod',A(V('Cánh'),1),2])),['send','Giải mã']]]],
[0,['receive','Giải mã'],S('Bận',1),['either',E(V('Hướng'),90),[S('i',A(V('X'),X(30,V('Cánh'))))],[S('i',A(V('Y'),X(30,V('Cánh'))))]],['either',G(V('i'),90),[S('Báo','Vượt vùng'),['say','Vượt vùng']],[['down'],['dir',V('Hướng')],['move',X(30,V('Cánh'))],['up'],S('X',['pos']),S('Y',['height']),C('Lượt',1),['push',J(J(V('Cánh'),' / '),V('Hướng')),'Dãy'],S('Báo','Đã ghi'),['say',''],['send','Đã ghi']]],S('Bận',0)],
[1,['click'],['say',J(J('Kho: ',V('X')),J(' / ',V('Y')))]],
[2,['receive','Giải mã'],['say',J('Cánh ',V('Cánh'))]],
[3,['receive','Đã ghi'],['say',J('Lượt ',V('Lượt'))]]
],
gestures:[T([P(-125,85,'Hoa'),P(0,85,'Hoa'),P(125,85,'Hoa'),H(1)],{Lượt:3,X:-30,Y:20,x:-30,y:20,list:'1 / 0,2 / 90,3 / 0',lines:3,say:'Kho: -30 / 20'}),T([P(0,85,'Hoa'),P(0,85,'Hoa'),P(0,85,'Hoa'),P(0,85,'Hoa')],{Lượt:3,X:90,Y:-100,Báo:'Vượt vùng',lines:3}),T([P(125,85,'Hoa'),P(125,85,'Hoa'),P(125,85,'Hoa')],{Lượt:2,X:-90,Y:80,Báo:'Vượt vùng',lines:2})],
bug:s=>bad(s,r=>r[0]==='move',['move',V('Cánh')]),
criteria:['Ba hoa có mã khác nhau thực sự nhận bấm','Giải mã số cánh và màu thành bước/hướng; không ra ngoài vùng','Ong vẽ đường và lưu đúng từng lệnh, báo vị trí cuối','Bản đồ mật · sai đơn vị bước','Bỏ nhân 30 sẽ không tới đúng kho mật.'],hint:'Mã dài hơn:Thử một lệnh 4 cánh nhưng vẫn kiểm biên.'
},
{
id:'S063',bg:'san-khau-nhac',positions:[[-45,-15],[45,-15],[0,0]],sizes:[25,25,100],layers:[1,2,3],vars:[],
guide:'Thỏ và Cáo đứng sau rèm. Giữ và kéo Rèm ngang khoảng 60 để hé một phần, kéo xa hơn để nhìn rõ. Kéo ngược lại để che, thử đoán bạn nào hiện trước.',
scripts:[
[2,['flag'],['go',0,0],['loop',[['if',['pressed'],[['if',L(['distance','_mouse_'],85),[['x',['mx']]]]]]]]],
[0,['click'],['say','Thỏ đây!']],
[1,['click'],['say','Cáo đây!']]
],
gestures:[T([{drag:[[0,0],[30,0],[65,0]]}],{thirdX:65,thirdY:0,x:-45,other:45}),T([{drag:[[0,0],[-50,0],[-100,0],[-150,0]]}],{thirdX:-150,thirdY:0}),T([{drag:[[0,0],[50,0],[100,0],[150,0]]},H(0)],{thirdX:150,say:'Thỏ đây!'})],
bug:s=>bad(s,r=>r[0]==='x'&&Array.isArray(r[1]),['x',0]),
criteria:['Rèm nằm trước hai bạn và che khuất lúc bắt đầu','Kéo rèm ngang thật, hé bên tùy hướng kéo','Kéo hết nhìn được Thỏ/Cáo; bấm bạn để xác nhận','Ai sau rèm · không theo chuột','Đặt x bằng 0 thì rèm không mở.'],hint:'Hé ít hơn:Thử kéo 40 pixel thay vì 65.'
},
{
id:'S069',bg:'khu-vuon',positions:[[0,0],[-140,-80],[125,85]],sizes:[42,24,65],layers:[3,2,1],vars:['Gần'],hiddenVars:[],
guide:'Di chuyển chuột (không cần bấm). Bạn nhỏ đi theo tay; nếu tay cách mầm dưới 60, mầm thu nhỏ, hoa khép. Rời tay ít nhất 60 thì mầm vươn, hoa nở.',
scripts:[
[0,['flag'],['go',0,0],['loop',[['either',L(['distance','_mouse_'],60),[S('Gần',1),['size',22],['send','Khép']],[S('Gần',0),['size',42],['send','Nở']]],['wait',0.1]]]],
[1,['flag'],['loop',[['go',['mx'],['my']],['wait',0.05]]]],
[2,['receive','Khép'],['wear','Một']],
[2,['receive','Nở'],['wear','Hai']]
],
gestures:[T([{mouse:[10,5]},D(0.5)],{Gần:1,size:22,thirdWear:1}),T([{mouse:[120,0]},D(0.5)],{Gần:0,size:42,thirdWear:2}),T([{mouse:[0,0]},D(0.3),{mouse:[100,0]},D(0.5)],{Gần:0,size:42,other:100,thirdWear:2})],
bug:s=>bad(s,r=>r[0]==='<'&&r[2]===60,G(['distance','_mouse_'],60),'condition'),
criteria:['Tay chuột thay đổi vị trí bạn nhỏ theo thời gian','Mầm đổi kích thước theo khoảng cách thật','Hoa khép/nở đồng bộ, cả khi rời tay','Mầm xấu hổ · cảm biến ngược','Đảo nhỏ hơn thành lớn hơn.'],hint:'Vùng nhạy hơn:Thay ngưỡng 60 bằng 80 và so hai vị trí.'
},
{
id:'S076',bg:'lop-hoc',positions:[[-125,-60],[115,-60],[0,95]],sizes:[32,32,75],vars:['Chọn','Câu','i','Từ','Đáp'],hiddenVars:['Câu','Đáp','i'],lists:{CâuHỏi:['Bạn thích đọc sách','Bạn có thích toán','Bạn chơi cùng ai']},
guide:'Bấm Lá thư để đổi câu hỏi; bấm Bạn nhỏ đọc câu. Bạn đồng hành dò từ cuối bằng cách đi lùi từ ký tự cuối đến dấu cách, rồi mở lời đáp bằng từ đó. Thử ba câu, không gõ sẵn từ cuối.',
scripts:[
[0,['flag'],S('Chọn',1),S('Câu',I(1,'CâuHỏi')),S('Từ',''),S('Đáp','')],
[2,['click'],S('Chọn',A(['mod',V('Chọn'),3],1)),S('Câu',I(V('Chọn'),'CâuHỏi')),['say',V('Câu')]],
[0,['click'],['say',V('Câu')],['wait',0.8],['say',''],['send','Đáp']],
[2,['receive','Đáp'],['say','']],
[1,['receive','Đáp'],S('Từ',''),S('i',['strLen',V('Câu')]),['until',['hoặc',E(V('i'),0),E(['letter',V('i'),V('Câu')],' ')],[S('Từ',J(['letter',V('i'),V('Câu')],V('Từ'))),C('i',-1)]],S('Đáp',J(V('Từ'),' - mình sẽ kể cho bạn!')),['say',V('Đáp')]]
],
gestures:[T([H(0),D(1.4)],{Chọn:1,Từ:'sách',Đáp:'sách - mình sẽ kể cho bạn!',say:'sách - mình sẽ kể cho bạn!'}),T([H(2),H(0),D(1.4)],{Chọn:2,Từ:'toán',Đáp:'toán - mình sẽ kể cho bạn!'}),T([H(2),H(2),H(0),D(1.4)],{Chọn:3,Từ:'ai',Đáp:'ai - mình sẽ kể cho bạn!'})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Từ'&&Array.isArray(r[2]),S('Từ',J(V('Từ'),['letter',V('i'),V('Câu')]))),
criteria:['Lá thư đổi được câu hỏi thật, không mã hóa cứng từ cuối','Dò từng ký tự từ cuối đến dấu cách, ghép đúng thứ tự','Lời đáp bắt đầu bằng từ cuối tương ứng cả ba câu','Bạn trả lời · ghép ngược','Đảo vị trí hai phần kết hợp khiến từ bị đảo.'],hint:'Câu mới:Thay một câu hỏi trong danh sách và kiểm từ cuối.',printCompact:true
},
{
id:'S085',bg:'khu-vuon',positions:[[-100,-65],[150,90],[0,100],[85,-65]],sizes:[34,27,70,45],vars:['Còn','Mầm','HoaN','Khát','Báo','Bận'],hiddenVars:['Bận'],
guide:'Vườn có 6 giọt. Bấm Mầm cây hoặc Hoa để phân một giọt vào luống tương ứng. Mỗi giọt chỉ tính một lần, Mầm cần 3, Hoa cần 2. Ong kiểm đếm: khi hết nước, báo số luống còn khát. Bấm thêm không được trừ âm. Cờ xanh cấp lại.',
scripts:[
[0,['flag'],S('Còn',6),S('Mầm',0),S('HoaN',0),S('Khát',2),S('Báo','Chia nước'),S('Bận',0),['size',30],['wear','Một'],['send','Đặt lại']],
[0,['click'],['if',G(V('Còn'),0),[C('Mầm',1),C('Còn',-1),['send','Mầm']]]],
[3,['click'],['if',G(V('Còn'),0),[C('HoaN',1),C('Còn',-1),['send','Hoa']]]],
[0,['receive','Mầm'],['either',L(V('Mầm'),3),[['size',30]],[['size',58],['wear','Hai']]],['send','Kiểm']],
[3,['receive','Hoa'],['either',L(V('HoaN'),2),[['wear','Một']],[['wear','Hai'],['size',65]]],['send','Kiểm']],
[1,['receive','Kiểm'],S('Khát',0),['if',L(V('Mầm'),3),[C('Khát',1)]],['if',L(V('HoaN'),2),[C('Khát',1)]],['either',E(V('Còn'),0),[S('Báo',J('Luống khát: ',V('Khát'))),['say',V('Báo')]],[S('Báo',J('Còn ',V('Còn')))]],['send','Giọt']],
[2,['receive','Giọt'],['size',A(20,X(8,V('Còn')))],['either',E(V('Còn'),0),[['hide']],[['show']]]],
[2,['receive','Đặt lại'],['show'],['size',70]],
[3,['receive','Đặt lại'],['wear','Một'],['size',45]]
],
gestures:[T([H(0),H(0),H(0),H(3),H(3),H(3)],{Còn:0,Mầm:3,HoaN:3,Khát:0,size:58,fourthWear:2,Báo:'Luống khát: 0',thirdVisible:0}),T([H(0),H(0),H(0),H(0),H(0),H(0),H(3)],{Còn:0,Mầm:6,HoaN:0,Khát:1,Báo:'Luống khát: 1',fourthWear:1}),T([H(3),H(3),H(3),H(3),H(3),H(3)],{Còn:0,Mầm:0,HoaN:6,Khát:1,Báo:'Luống khát: 1',size:30}),T([H(0),H(3)],{Còn:4,Mầm:1,HoaN:1,Khát:2,thirdVisible:1})],
bug:s=>bad(s,r=>r[0]==='<'&&Array.isArray(r[1])&&r[1][1]==='Mầm'&&r[2]===3,G(V('Mầm'),2),'condition'),
criteria:['Chia nước bằng bấm từng luống, không âm','So ngưỡng 3 và 2 riêng, đổi hình theo phần nhận','Ong đếm đúng luống khát khi hết 6 giọt','Vườn khát · ngưỡng ngược','Đảo điều kiện Mầm, cây đủ nước vẫn héo.'],hint:'Tối ưu nước:Chia 5 giọt để cả hai luống hết khát.',printCompact:true
},
{
id:'S095',bg:'san-khau-nhac',positions:[[-125,-65],[125,-65],[-60,100],[0,115],[180,-125]],sizes:[30,30,32,35,36],vars:['Giây','Soạn','Đang','Cảnh','Tổng','Vai','i','Chờ'],hiddenVars:['Vai','i','Chờ'],lists:{VaiL:[],TG:[],Dãy:[]},visibleLists:{Dãy:[330,5,146,150]},printCompact:true,
guide:'Bấm Bạn nhỏ hoặc Rô-bốt để xếp 3 cảnh (vai A/B). Trước mỗi cảnh bấm Thẻ số đổi thời lượng 1,2,3 giây. Khi đủ 3 mục, bấm Đồng hồ để diễn theo thứ tự đã chọn. Mỗi vai vào giữa sân đúng lúc, vai kia chờ; Tổng cộng thời lượng. Cờ xanh lập lịch mới.',
scripts:[
[0,['flag'],S('Giây',1),S('Soạn',0),S('Đang',0),S('Cảnh',0),S('Tổng',0),['wipe','VaiL'],['wipe','TG'],['wipe','Dãy'],['go',-125,-65],['wear','Một']],
[1,['flag'],['go',125,-65],['wear','Một']],
[4,['flag'],['wear','Một']],
[0,['click'],['if',L(V('Soạn'),3),[S('Vai','A'),['send','Xếp']]]],
[1,['click'],['if',L(V('Soạn'),3),[S('Vai','B'),['send','Xếp']]]],
[2,['click'],['if',L(V('Soạn'),3),[S('Giây',A(['mod',V('Giây'),3],1))]]],
[3,['click'],['if',E(V('Soạn'),3),[['if',E(V('Đang'),0),[['send','Xếp']]]]]],
[4,['receive','Xếp'],['either',L(V('Soạn'),3),[['push',V('Vai'),'VaiL'],['push',V('Giây'),'TG'],['push',J(J(V('Vai'),' / '),V('Giây')),'Dãy'],C('Soạn',1)],[S('Đang',1),['wear','Hai'],S('i',0),S('Tổng',0),['wipe','Dãy'],['repeat',3,[C('i',1),S('Cảnh',V('i')),S('Vai',I(V('i'),'VaiL')),S('Chờ',I(V('i'),'TG')),['either',E(V('Vai'),'A'),[['send','A']],[['send','B']]],C('Tổng',V('Chờ')),['push',J(J(V('Vai'),' xong '),V('Tổng')),'Dãy']]],S('Đang',0),['wear','Một'],['say',J('Hết vở: ',V('Tổng'))]]]],
[0,['receive','A'],['go',0,-20],['wear','Hai'],['wait',V('Chờ')],['wear','Một'],['go',-125,-65]],
[1,['receive','B'],['go',0,-20],['wear','Hai'],['wait',V('Chờ')],['wear','Một'],['go',125,-65]]
],
gestures:[T([H(0),H(2),H(1),H(0),H(3),D(5.8)],{Soạn:3,Cảnh:3,Tổng:5,Đang:0,list:'A xong 1,B xong 3,A xong 5',x:-125,other:125,say:'Hết vở: 5'}),T([H(1),H(1),H(0),H(3),D(3.8)],{Soạn:3,Tổng:3,Cảnh:3,list:'B xong 1,B xong 2,A xong 3',Đang:0}),T([H(2),H(2),H(1),H(0),H(2),H(1),H(3),D(7.8)],{Soạn:3,Tổng:7,Cảnh:3,list:'B xong 3,A xong 6,B xong 7',Đang:0}),T([H(0),H(2)],{Soạn:1,Giây:2,Đang:0,Cảnh:0,list:'A / 1'})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Chờ',S('Chờ',1)),
criteria:['Lập được lịch 3 vai và thời lượng độc lập','Duyệt đúng thứ tự, chỉ vai đúng vào sân và chờ đủ giây','Lịch đã diễn ghi tên vai cùng tổng giây tích lũy','Đạo diễn nhí · bỏ thời lượng','Luôn đặt Chờ=1 nên lịch sai.'],hint:'Đổi thứ tự:Thử B-A-B với thời lượng 2-1-3.'
}
,
{
id:'S113',bg:'khu-vuon',positions:[[-100,-50],[100,80],[100,-65]],sizes:[30,35,60],vars:['Mức'],
guide:'Giữ chuột tại Ong ở gốc trái: Ong bay lên theo từng mức, biến Mức hiện cao dần (không cần loa). Thả chuột, Ong dừng; bấm cờ xanh để hạ xuống và bắt đầu lại.',
scripts:[
[0,['flag'],S('Mức',0),['go',-100,-50],['loop',[['if',['pressed'],[['if',L(['mx'],0),[['if',L(V('Mức'),3),[C('Mức',1),['dy',30],['wait',0.4]]]]]]]]]]
],
gestures:[T([{hold:{x:-100,y:-50,until:{Mức:3}}}],{Mức:3,y:40}),T([D(1)],{Mức:0,y:-50}),T([{hold:{x:-100,y:-50,until:{Mức:1}}},D(1)],{Mức:1,y:-20}),T([{drag:[[100,-50],[110,0],[120,50]]}],{Mức:0,y:-50}),T([{hold:{x:-100,y:-50,until:{Mức:3}}},D(1)],{Mức:3,y:40})],
bug:s=>bad(s,r=>r[0]==='dy',['dy',-30]),
criteria:['Giữ chuột để Ong lên từng mức','Thả chuột thì dừng; giới hạn tối đa 3 mức','Biến Mức hiển thị tín hiệu trực quan, cờ xanh đặt lại','Cao độ · hướng ngược','Đổi tăng y thành giảm y.'],hint:'Mức thấp:Thử giảm bước 30 còn 20.'
},
{
id:'S119',bg:'ao-sen',positions:[[-120,-80],[120,40],[0,100],[0,140]],sizes:[30,30,38,45],vars:['Rơi','Chạm'],
guide:'Bấm Mây: giọt nước rơi xuống mặt ao y=-65. Nốt nhạc chỉ đổi thành tín hiệu Gợn nước và Cá báo khi giọt đã tới mặt ao. Không cần âm thanh. Bấm khi giọt đang rơi không sinh thêm lượt.',
scripts:[
[0,['flag'],S('Rơi',0),S('Chạm',0),['say','Chờ']],
[2,['flag'],['go',0,100],['hide']],
[3,['click'],['if',E(V('Rơi'),0),[['send','Mưa']]]],
[2,['receive','Mưa'],S('Rơi',1),['show'],['go',0,100],['glide',1,0,-65],C('Chạm',1),['send','Gợn'],['hide'],S('Rơi',0)],
[1,['flag'],['wear','Một']],
[1,['receive','Gợn'],['wear','Hai'],['say','Gợn nước']],
[0,['receive','Gợn'],['say',J('Đã chạm ',V('Chạm'))]]
],
gestures:[T([H(3),D(1.4)],{Chạm:1,Rơi:0,thirdY:-65,thirdVisible:0,otherWear:2}),T([D(1)],{Chạm:0,Rơi:0,thirdVisible:0,otherWear:1}),T([H(3),D(0.2)],{Chạm:0,Rơi:1,thirdVisible:1}),T([H(3),D(1.4),H(3),D(1.4)],{Chạm:2,Rơi:0,thirdY:-65})],
bug:s=>bad(s,r=>r[0]==='glide',['glide',1,0,-25]),
criteria:['Mây khởi động giọt thật, không tự chạy','Giọt rơi tới y=-65 mới ghi một lượt','Cá và Nốt nhạc báo tín hiệu hình sau va chạm','Mưa · chạm non','Đổi điểm cuối thành -25.'],hint:'Giọt chậm:Đổi 1 giây thành 1,5 giây.'
},
{
id:'S126',bg:'ao-sen',positions:[[-125,-70],[-100,90],[105,90]],sizes:[45,38,45],vars:['Mã','Số','Đúng'],hiddenVars:['Số'],
guide:'Gõ mã bằng hai nút hình: Chuông là ngắn (N), Phao là dài (D). Mẫu cần N-D-N. Mỗi bấm nối đúng ký tự vào Mã. Đủ ba ký tự, thuyền đi nếu trùng mẫu; sai thì ở bến. Bấm thuyền để thử lại. Không cần loa.',
scripts:[
[0,['flag'],S('Mã',''),S('Số',0),S('Đúng',0),['go',-125,-70]],
[0,['click'],S('Mã',''),S('Số',0),S('Đúng',0),['go',-125,-70],['send','Làm lại']],
[2,['flag'],['wear','Một']],
[2,['receive','Làm lại'],['wear','Một']],
[1,['click'],['if',L(V('Số'),3),[S('Mã',J(V('Mã'),'N')),['send','Đọc']]]],
[2,['click'],['if',L(V('Số'),3),[S('Mã',J(V('Mã'),'D')),['wear','Hai'],['send','Đọc']]]],
[0,['receive','Đọc'],C('Số',1),['if',E(V('Số'),3),[['either',E(V('Mã'),'NDN'),[S('Đúng',1),['glide',0.6,125,-70],['say','Đúng mã']],[['say','Sai mã']]]]]]
],
gestures:[T([H(1),H(2),H(1),D(0.9)],{Mã:'NDN',Đúng:1,x:125}),T([H(2),H(1),H(1),D(1)],{Mã:'DNN',Đúng:0,x:-125}),T([H(1),H(2)],{Mã:'ND',Đúng:0,x:-125}),T([H(1),H(2),H(1),D(0.9),H(0)],{Mã:'',Đúng:0,x:-125})],
bug:s=>bad(s,r=>r[0]==='='&&r[2]==='NDN',E(V('Mã'),'DNN'),'condition'),
criteria:['Hai nút tạo chuỗi tín hiệu thật','Thêm từng ký tự, dừng đúng ba','So đúng NDN thì thuyền mới đi, sai hoặc thiếu không đi','Mã · đối chiếu nhầm','Đổi mã chuẩn thành DNN.'],hint:'Mã mới:Thử D-N-D và sửa điều kiện.'
},
{
id:'S135',bg:'nui-rung',positions:[[-135,-50],[125,-50],[-110,125],[80,125],[0,30]],sizes:[38,32,30,30,42],vars:['Xa','Trễ','Mức','Đáp','Bận','i'],hiddenVars:['i','Bận'],
guide:'Bấm Thẻ số chọn xa 1,2,3; Mốc vàng dịch tới vị trí tương ứng. Bấm Nốt nhạc phát tín hiệu hình, Cú đáp sau Xa×0,5 giây, mức đáp nhỏ đi khi xa. Đồng hồ ghi các nửa giây đang chờ. Không cần loa.',
scripts:[
[0,['flag'],S('Xa',1),S('Trễ',0),S('Mức',0),S('Đáp',0),S('Bận',0),['wear','Một'],['send','Mốc'],['send','Chờ']],
[2,['click'],['if',E(V('Bận'),0),[S('Xa',A(['mod',V('Xa'),3],1)),['send','Mốc']]]],
[4,['receive','Mốc'],['x',M(X(V('Xa'),60),120)]],
[0,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Đáp',0),S('Trễ',0),S('Mức',0),['send','Chờ'],['wear','Hai'],['say','Tín hiệu gốc'],['send','Đếm'],['send','Vọng'],['wear','Một'],['say',''],S('Bận',0)]]],
[1,['receive','Chờ'],['wear','Một'],['say','']],
[3,['receive','Đếm'],['repeat',V('Xa'),[['wait',0.5],C('Trễ',0.5),['say',J('Trễ ',V('Trễ'))]]]],
[1,['receive','Vọng'],S('Mức',M(100,X(V('Xa'),25))),S('Đáp',1),['wear','Hai'],['say',J('Đáp mức ',V('Mức'))]]
],
gestures:[T([H(0),D(1.2)],{Xa:1,Trễ:0.5,Mức:75,Đáp:1,fifthX:-60}),T([H(2),H(0),D(1.6)],{Xa:2,Trễ:1,Mức:50,Đáp:1,fifthX:0}),T([H(2),H(2),H(0),D(0.3)],{Xa:3,Đáp:0}),T([H(2),H(2),H(0),D(2.1)],{Xa:3,Trễ:1.5,Mức:25,Đáp:1,fifthX:60}),T([H(0),D(1.2),H(2),H(2),H(0),D(0.3)],{Xa:3,Mức:0,Đáp:0,otherWear:1})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Mức'&&Array.isArray(r[2]),S('Mức',100)),
criteria:['Ba mức khoảng cách điều khiển mốc thật','Tín hiệu đáp chỉ sau đủ số nửa giây','Mức đáp 75/50/25 theo khoảng cách, báo trực quan','Tiếng vọng · không giảm mức','Luôn đặt mức đáp bằng 100.'],hint:'Đổi tỉ lệ:Thử giảm 20 mỗi mức xa.',printCompact:true
},
{
id:'S145',bg:'san-khau-nhac',positions:[[-148,-35],[150,5],[150,125],[170,-115],[-65,140]],sizes:[31,29,26,25,25],vars:['Vị trí','Chọn','Lượt','i','Sai khác','Báo'],hiddenVars:['i','Vị trí','Sai khác','Báo'],lists:{Gốc:['A','B','A','C'],Đổi:[],Dãy:[]},visibleLists:{Dãy:[190,65,100,280]},
guide:'Đồng hồ đổi chỗ sai 1..4. Bấm Nốt nhạc xem hai dãy 4 ký hiệu, lần lượt hiện từng ký hiệu. Dãy hai có đúng một chữ D thay thế. Thẻ số chọn vị trí khác, Cú xác nhận, Bạn nhỏ báo đúng/sai. Không cần loa.',
scripts:[
[0,['flag'],S('Vị trí',1),S('Chọn',1),S('Lượt',0),S('Sai khác',0),S('Báo','Xem hai lượt'),['wipe','Đổi'],['wipe','Dãy']],
[4,['click'],['if',['not',E(V('Lượt'),1)],[S('Vị trí',A(['mod',V('Vị trí'),4],1)),S('Lượt',0),['wipe','Dãy']]]],
[2,['click'],['if',['not',E(V('Lượt'),1)],[S('Chọn',A(['mod',V('Chọn'),4],1))]]],
[0,['click'],['if',['not',E(V('Lượt'),1)],[S('Lượt',1),S('i',0),['wipe','Đổi'],['wipe','Dãy'],['repeat',4,[C('i',1),['say',I(V('i'),'Gốc')],['push',I(V('i'),'Gốc'),'Dãy'],['wait',0.25],['either',E(V('i'),V('Vị trí')),[['push','D','Đổi']],[['push',I(V('i'),'Gốc'),'Đổi']]]]],S('i',0),['push','---','Dãy'],['repeat',4,[C('i',1),['say',I(V('i'),'Đổi')],['push',I(V('i'),'Đổi'),'Dãy'],['wait',0.25]]],['say',''],S('Lượt',2)]]],
[1,['click'],['if',E(V('Lượt'),2),[S('Sai khác',0),S('i',0),['repeat',4,[C('i',1),['if',['not',E(I(V('i'),'Gốc'),I(V('i'),'Đổi'))],[S('Sai khác',V('i'))]]]],['either',E(V('Chọn'),V('Sai khác')),[S('Báo','Đúng')],[S('Báo','Sai')]],['send','Kết quả']]]],
[3,['receive','Kết quả'],['say',J(J(V('Báo'),': '),V('Sai khác'))]]
],
gestures:[T([H(4),H(2),H(0),D(2.8),H(1)],{Lượt:2,Chọn:2,'Sai khác':2,Báo:'Đúng',list:'A,B,A,C,---,A,D,A,C'}),T([H(4),H(0),D(2.8),H(1)],{Lượt:2,Chọn:1,'Sai khác':2,Báo:'Sai',list:'A,B,A,C,---,A,D,A,C'}),T([H(4),H(4),H(2),H(2),H(0),D(2.8),H(1)],{'Sai khác':3,Báo:'Đúng',Chọn:3,list:'A,B,A,C,---,A,B,D,C'}),T([H(1)],{Lượt:0,'Sai khác':0,Báo:'Xem hai lượt'})],
bug:s=>bad(s,r=>r[0]==='='&&Array.isArray(r[1])&&r[1][1]==='Chọn',E(V('Chọn'),1),'condition'),
criteria:['Tạo hai dãy theo vị trí đổi, trình chiếu từng ký hiệu','So từng phần tử để tìm duy nhất vị trí khác','Chọn rồi đối chiếu đúng/sai, có bằng chứng hai dãy','Tìm khác · luôn chọn vị trí 1','Thay điều kiện bằng chọn=1, thử đổi vị trí.'],hint:'Dãy dài hơn:Thêm phần tử thứ 5 và cập nhật số vòng lặp.',printCompact:true
}
,
{
id:'S163',bg:'dong-co',positions:[[0,-95],[-170,-80],[14,127.2]],sizes:[15,27,70],layers:[1,2,3],vars:[],pen:true,
guide:'Chân cột nằm ngay dưới cờ tại x=0. Đặt chuột ở chân cột, giữ và kéo thẳng lên tới gốc cờ. Bút chỉ đổi y nên nét đứng kể cả khi tay hơi lệch ngang; thả chuột thì nhấc bút. Cờ xanh xóa.',
scripts:[
[0,['flag'],['up'],['go',0,-95],['clear'],['loop',[['either',['pressed'],[['down'],['go',['pos'],['my']]],[['up']]]]]],
[1,['flag'],['say','Kéo lên!']]
],
gestures:[T([{drag:[[0,-95],[10,0],[25,55],[25,95]]}],{x:0,y:95,penLength:190,minY:-95,maxX:0}),T([{drag:[[0,-95],[0,-40],[0,20]]}],{x:0,y:20,penLength:115,minY:-95,maxX:0}),T([D(1)],{x:0,y:-95,lines:0})],
bug:s=>bad(s,r=>r[0]==='go'&&Array.isArray(r[1]),['go',['mx'],['my']]),
criteria:['Bắt đầu ở chân cột, cờ xanh xóa','Giữ chuột vẽ nét đứng, thả nhấc bút','Tay lệch x vẫn đi cùng cột tới cờ','Nét đứng · lệch x','Dùng tọa độ x chuột sẽ tạo nét xiên.'],hint:'Cột thấp hơn:Kéo dừng ở y=40.'
},
{
id:'S170',bg:'san-khau-nhac',positions:[[-70,-80],[-160,110],[45,-115]],sizes:[28,30,25],vars:['Góc'],pen:true,
guide:'Kéo Rèm (tay quạt) ngang bên phải; số Góc bằng nửa x của tay. Bấm Bạn nhỏ để vẽ 4 nan từ gốc (-70,-80), từ hướng 0 đến đúng góc tay chia đều 3 khoảng. Cờ xanh xóa.',
scripts:[
[0,['flag'],S('Góc',30),['clear']],
[2,['flag'],['go',60,-115],['loop',[['if',['pressed'],[['if',G(['mx'],0),[['x',['mx']],S('Góc',['/', ['pos'],2])]]]]]]],
[1,['click'],['send','Mở']],
[0,['receive','Mở'],['clear'],['dir',0],['repeat',4,[['go',-70,-80],['down'],['move',85],['up'],['turn',['/',V('Góc'),3]]]]]
],
gestures:[T([{drag:[[60,-115],[90,-115],[120,-115]]},H(1)],{Góc:60,thirdX:120,lines:4,dir:80}),T([{drag:[[60,-115],[40,-115],[30,-115]]},H(1)],{Góc:15,lines:4,dir:20}),T([H(1)],{Góc:30,lines:4,dir:40})],
bug:s=>bad(s,r=>r[0]==='turn',['turn',V('Góc')]),
criteria:['Kéo được tay quạt để điều khiển góc','Bốn nan chung đúng một gốc','Góc tăng đều theo số đo thực; nan cuối đúng hướng tay','Quạt · không chia góc','Quay cả Góc sau mỗi nan thay vì chia 3.'],hint:'Sáu nan:Chia Góc thành 5 khoảng.'
},
{
id:'S176',bg:'san-truong',positions:[[-100,55],[-150,-100],[125,110]],sizes:[24,30,32],vars:['Rộng','Giữa'],pen:true,
guide:'Bấm Thẻ số để đổi chiều rộng 80,120,160. Bấm Bạn nhỏ: Bút vẽ ngang từ x=-100, quay về đúng trung điểm bằng Rộng/2, rồi vẽ thân xuống. Cờ xanh xóa.',
scripts:[
[0,['flag'],S('Rộng',80),S('Giữa',-60),['up'],['clear'],['go',-100,55]],
[2,['click'],S('Rộng',A(80,['mod',M(A(V('Rộng'),40),80),120]))],
[1,['click'],['send','Vẽ']],
[0,['receive','Vẽ'],['up'],['clear'],['go',-100,55],['dir',90],['width',4],['down'],['move',V('Rộng')],['up'],['turn',180],['move',['/',V('Rộng'),2]],S('Giữa',['pos']),['dir',180],['down'],['move',100],['up'],['say',J('Giữa x=',V('Giữa'))]]
],
gestures:[T([H(1)],{Rộng:80,Giữa:-60,x:-60,y:-45,lines:2}),T([H(2),H(1)],{Rộng:120,Giữa:-40,x:-40,y:-45,lines:2}),T([H(2),H(2),H(1)],{Rộng:160,Giữa:-20,x:-20,y:-45,lines:2})],
bug:s=>bad(s,r=>r[0]==='move'&&Array.isArray(r[1])&&r[1][0]==='/', ['move',V('Rộng')]),
criteria:['Chọn được ba độ rộng thực','Vẽ ngang, tính Rộng/2 và quay lại giữa','Thân T thẳng xuống từ đúng trung điểm','Chữ T · sai trung điểm','Quay về hết chiều rộng thay vì một nửa.'],hint:'Cỡ mới:Thay bước đổi 40 bằng 20.'
},
{
id:'S185',bg:'khu-vuon',positions:[[-30,-45],[155,-100],[155,95],[-30,-45]],sizes:[12,28,28,23],layers:[1,2,2,4],vars:['Cạnh','i','X','Y','Góc','Báo'],hiddenVars:['i','X','Y','Góc'],pen:true,
guide:'Cờ xanh vẽ lục giác đầu cạnh 45. Chạm trực tiếp một trong sáu Hoa ở giữa cạnh. Bút ghi điểm và hướng cạnh đó, quay lại cạnh, đảo hướng để vẽ lục giác phía ngoài. Ong cho vẽ lại cạnh đã chọn; Đồng hồ báo cạnh chung.',
scripts:[
[0,['flag'],S('Cạnh',0),S('Báo','Chọn cạnh'),['send','Vẽ']],
[3,['flag'],['go',-30,-45],['dir',90],['show'],['repeat',6,[['move',22.5],['clone','_myself_'],['move',22.5],['turn',-60]]],['hide']],
[3,['click'],S('Cạnh',A(['/', ['mod',M(90,['heading']),360],60],1)),['send','Vẽ']],
[1,['click'],['send','Vẽ']],
[0,['receive','Vẽ'],['clear'],['up'],['go',-30,-45],['dir',90],S('i',0),['width',3],['down'],['repeat',6,[C('i',1),['if',E(V('i'),V('Cạnh')),[S('X',['pos']),S('Y',['height']),S('Góc',['-',90,X(60,M(V('i'),1))])]],['move',45],['turn',-60]]],['up'],['if',G(V('Cạnh'),0),[['go',V('X'),V('Y')],['dir',V('Góc')],['move',45],['turn',180],['down'],['repeat',6,[['move',45],['turn',-60]]],['up'],S('Báo',J('Chung cạnh ',V('Cạnh'))),['send','Xong']]]],
[2,['receive','Xong'],['say',V('Báo')]]
],
gestures:[T([D(1.5),P(-7.5,-45,'Hoa'),D(2)],{Cạnh:1,Báo:'Chung cạnh 1',x:15,y:-45,lines:12,penLength:540,minY:-122.94,maxX:37.5}),T([D(1.5),P(26.25,-25.51,'Hoa'),D(2)],{Cạnh:2,Báo:'Chung cạnh 2',x:37.5,y:-6.03,lines:12,penLength:540,minY:-83.97,maxX:105}),T([D(1.5),P(26.25,13.46,'Hoa'),D(2)],{Cạnh:3,Báo:'Chung cạnh 3',x:15,y:32.94,lines:12,penLength:540,minY:-45,maxY:71.91}),T([D(2)],{Cạnh:0,Báo:'Chọn cạnh',lines:6,penLength:270,flowerCount:6})],
bug:s=>bad(s,r=>r[0]==='move'&&r[1]===45,['move',40]),
criteria:['Chạm một trong sáu dấu Hoa giữa cạnh thực','Ghi điểm và hướng đầu cạnh trong vòng lặp','Vẽ lục giác bên kia cùng cạnh, đúng hình và đúng điểm cuối','Lục giác · khác chiều dài','Đổi chiều dài cạnh lục giác đầu thành 40, hai ô không cùng cạnh.'],hint:'Cạnh mới:Đổi cạnh dài 45 thành 40.',printCompact:true
},
{
id:'S195',bg:'dong-co',positions:[[-120,-80],[-170,-132],[155,125],[170,-125],[-10,145]],sizes:[14,25,25,27,42],vars:['Bước','Cạnh','Đoạn','Dư','Tổng','i','Báo','Mẫu'],hiddenVars:['i','Mẫu','Cạnh','Đoạn','Tổng','Báo'],pen:true,lists:{Dãy:[]},visibleLists:{Dãy:[340,110,125,145]},
guide:'Bấm Thẻ số để chọn bước mẫu 30,40,50. Bấm Đồng hồ đổi mẫu vuông/nhô. Bấm Bạn nhỏ: Bút đi bốn cạnh hình vuông dài 160. Mỗi cạnh lặp mẫu theo số đoạn nguyên vừa đủ; vẽ phần dư bằng nét thẳng, quay 90° chính xác. Cờ báo tổng phần dư, cờ xanh xóa.',
scripts:[
[0,['flag'],S('Bước',30),S('Mẫu',0),S('Cạnh',0),S('Tổng',0),S('Dư',0),S('Báo','Chọn mẫu'),['wipe','Dãy'],['up'],['clear'],['go',-120,-80]],
[2,['click'],S('Bước',A(30,['mod',M(A(V('Bước'),10),30),30]))],
[3,['click'],S('Mẫu',M(1,V('Mẫu'))),['say',J('Mẫu ',V('Mẫu'))]],
[1,['click'],['send','Viền']],
[0,['receive','Viền'],['clear'],['wipe','Dãy'],['up'],['go',-120,-80],['dir',90],S('Cạnh',0),S('Tổng',0),S('Dư',['mod',160,V('Bước')]),S('Đoạn',['/',M(160,V('Dư')),V('Bước')]),['width',3],['down'],['repeat',4,[C('Cạnh',1),['repeat',V('Đoạn'),[['turn',-90],['move',A(8,X(5,V('Mẫu')))],['turn',90],['move',V('Bước')],['turn',90],['move',A(8,X(5,V('Mẫu')))],['turn',-90]]],['if',G(V('Dư'),0),[['move',V('Dư')]]],C('Tổng',V('Dư')),['push',J(J('Cạnh ',V('Cạnh')),J(' dư ',V('Dư'))),'Dãy'],['turn',-90]]],['up'],S('Báo',J('Dư cuối ',V('Dư'))),['send','Xong']],
[4,['receive','Xong'],['say',V('Báo')]]
],
gestures:[T([H(1),D(5)],{Bước:30,Cạnh:4,Dư:10,Tổng:40,x:-120,y:-80,lines:64,penLength:960,list:'Cạnh 1 dư 10,Cạnh 2 dư 10,Cạnh 3 dư 10,Cạnh 4 dư 10'}),T([H(2),H(1),D(5)],{Bước:40,Cạnh:4,Dư:0,Tổng:0,x:-120,y:-80,lines:48,penLength:896}),T([H(2),H(2),H(3),H(1),D(5)],{Bước:50,Cạnh:4,Dư:10,Tổng:40,x:-120,y:-80,lines:40,penLength:952})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Dư'&&Array.isArray(r[2]),S('Dư',0)),
criteria:['Chọn bước và mẫu viền độc lập','Tính số đoạn nguyên và dư, lặp đúng bốn cạnh','Quay góc đúng, khép kín, ghi dư từng cạnh','Viền · bỏ phần dư','Bỏ phần dư khiến đường không khép chính xác.'],hint:'Khung khác:Đổi cạnh 160 thành 180.',printCompact:true
}
]};
