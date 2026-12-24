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
]};
