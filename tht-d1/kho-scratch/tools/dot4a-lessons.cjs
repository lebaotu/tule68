module.exports=({V,E,L,G,A,M,X,abs,J,S,C,I,H,T,D,P,findPath})=>{
const bad=(s,p,w,kind='variable')=>({path:findPath(s,p),kind,wrong:w});
const or=(a,b)=>['hoặc',a,b],not=a=>['not',a],and=(a,b)=>['và',a,b];
const at=(a,b)=>['ofX',a,b];
return [
{
id:'S027',bg:'dong-co',positions:[[-130,-95],[-130,-30],[208,65]],sizes:[22,22,50],pen:true,vars:['Đổi','Bận'],hiddenVars:['Bận'],
guide:'Bấm Cờ để cả hai đi từ trái sang phải 260 bước, lên 130 bước, nhưng Thỏ đi ngang trước còn Rùa đi dọc trước. Bấm lần nữa đổi thứ tự. Hai nét màu có độ dài bằng nhau; về đích cùng vùng.',
scripts:[
[2,['flag'],S('Đổi',0),S('Bận',0),['clear']],
[2,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Đổi',M(1,V('Đổi'))),['clear'],['send','Đường'],S('Bận',0)]]],
[0,['receive','Đường'],['up'],['go',-130,-95],['penColor','#1f84a8'],['width',3],['down'],['either',E(V('Đổi'),1),[['glide',.6,130,-95],['glide',.6,130,35]],[['glide',.6,-130,35],['glide',.6,130,35]]],['up']],
[1,['receive','Đường'],['up'],['go',-130,-30],['penColor','#c37825'],['width',3],['down'],['either',E(V('Đổi'),1),[['glide',.6,-130,100],['glide',.6,130,100]],[['glide',.6,130,-30],['glide',.6,130,100]]],['up']]
],
gestures:[T([H(2),D(1.8)],{Đổi:1,x:130,y:35,other:130,otherY:100,penLength:780}),T([H(2),D(.35)],{Đổi:1,y:-95,other:-130}),T([H(2),D(1.8),H(2),D(1.8)],{Đổi:0,x:130,y:35,other:130,otherY:100,penLength:780})],
bug:s=>bad(s,r=>r[0]==='glide'&&r[2]===130&&r[3]===35,['glide',.6,130,15]),criteria:['Hai bạn đi ngang/dọc theo thứ tự trái nhau','Bấm lại đổi thứ tự, không chen lượt đang chạy','Đến hai điểm cùng cột, tổng đường của mỗi bạn 390 bước','Đường lệch · đoạn cuối ngắn','Đổi y đích Thỏ từ 35 thành 15.'],hint:'Đổi lộ trình:Thử cùng đi 200 ngang và 100 dọc, vẫn bằng nhau.'
},
{
id:'S037',bg:'dong-co',positions:[[-170,-100],[170,-105],[0,0],[0,0]],sizes:[24,25,100,65],layers:[3,4,1,2],upright:false,rotationStyle:'all around',vars:['Cánh','Góc','N','Bước'],hiddenVars:['Bước'],
guide:'Bấm Ong để chọn 4, 5 hoặc 6 cánh; Bướm đặt lại cùng số cánh. Bấm cánh hồng ngoài nhụy: cánh quay từng góc 360 chia số cánh và để lại một cánh đã đặt. Khi đủ, bông hoa khép một vòng, không thêm cánh nữa.',
scripts:[
[2,['flag'],S('N',4),S('Cánh',0),S('Góc',90),S('Bước',90),['dir',90],['show']],
[0,['click'],S('N',A(4,['mod',M(V('N'),3),3])),['send','Mới']],
[1,['click'],['send','Mới']],
[2,['receive','Mới'],['remove'],S('Cánh',0),S('Góc',90),S('Bước',['/',360,V('N')]),['dir',90],['show']],
[2,['click'],['if',and(L(V('Cánh'),V('N')),E(['heading'],V('Góc'))),[C('Cánh',1),['clone','_myself_'],C('Góc',V('Bước')),['if',G(V('Góc'),180),[C('Góc',-360)]],['dir',V('Góc')],['if',E(V('Cánh'),V('N')),[['hide'],['send','Đủ']]]]]],
[3,['receive','Đủ'],['say','Khép vòng']]
],
gestures:[T([H(2),H(2),H(2),H(2)],{N:4,Cánh:4,say:'Khép vòng',petals:4,petalDirs:'-90,0,90,180'}),T([H(2),H(2)],{N:4,Cánh:2,Góc:-90,petals:3}),T([H(0),H(2)],{N:5,Cánh:1,Góc:162,petals:2}),T([H(0),H(0),H(2),H(2)],{N:6,Cánh:2,Góc:-150,petals:3}),T([H(2),H(2),H(1),H(2)],{N:4,Cánh:1,Góc:180,petals:2})],
bug:s=>bad(s,r=>r[0]==='add'&&r[1]==='Cánh',C('Cánh',2)),criteria:['Chọn số cánh và tính góc 360/N','Mỗi bấm đặt một cánh thật quanh cùng tâm','Đủ N thì khóa, đổi N phải bỏ các bản sao cũ','Hoa thiếu · đếm đôi','Mỗi bấm tăng Cánh 2 thay vì 1.'],hint:'Đổi số cánh:Thử 8 cánh, góc 45 độ.',printCompact:true
},
{
id:'S038',bg:'duong-pho',positions:[[-180,-55],[0,100],[110,-120],[0,10]],sizes:[26,25,37,55],layers:[4,3,1,2],vars:['Ga','Bậc','Đoạn','Bận','i'],hiddenVars:['i','Bận'],lists:{Dãy:[]},visibleLists:{Dãy:[315,10,150,170]},
guide:'Rô-bốt chọn ga tối đa 2 hoặc 3. Bấm Cầu thang để xe chạy từng bậc từ 1 lên ga, rồi giảm từng bậc về 1. Mỗi bậc đi 20 nhân bậc; bảng lưu quãng đường mỗi bậc. Không chạy chồng lượt.',
scripts:[
[2,['flag'],S('Ga',3),S('Bậc',0),S('Đoạn',0),S('Bận',0),['wipe','Dãy']],
[1,['click'],['if',E(V('Bận'),0),[S('Ga',M(5,V('Ga'))),['say',J('Ga ',V('Ga'))],['send','Đích']]]],
[2,['click'],['if',E(V('Bận'),0),[S('Bận',1),['send','Chạy'],S('Bận',0)]]],
[0,['receive','Chạy'],['go',-180,-55],['wipe','Dãy'],S('Bậc',1),S('Đoạn',0),['repeat',V('Ga'),[['send','Bậc'],C('Bậc',1)]],C('Bậc',-2),['repeat',M(V('Ga'),1),[['send','Bậc'],C('Bậc',-1)]],['say','Dừng']],
[3,['flag'],['go',0,10]],
[3,['receive','Đích'],['go',M(X(100,V('Ga')),300),10]],
[0,['receive','Bậc'],S('Đoạn',X(20,V('Bậc'))),['repeat',3,[['dx',['/',V('Đoạn'),3]],['wait',.12]]],['push',V('Đoạn'),'Dãy']]
],
gestures:[T([H(2),D(3.5)],{Ga:3,Bậc:0,x:0,fourthX:0,list:'20,40,60,40,20'}),T([H(1),H(2),D(2)],{Ga:2,x:-100,fourthX:-100,list:'20,40,20'}),T([H(2),D(3.5),H(1),H(2),D(2)],{Ga:2,x:-100,fourthX:-100,list:'20,40,20'})],
bug:s=>bad(s,r=>r[0]==='add'&&r[1]==='Bậc'&&r[2]===-1,C('Bậc',1)),criteria:['Chọn đúng ga tối đa trước chuyến','Ba nhịp bằng thời lượng mỗi bậc, đoạn đi bằng 20 nhân bậc','Giảm bậc trước khi dừng, bảng phản ánh mỗi đoạn','Không hạ ga · tăng khi về','Đổi giảm Bậc thành tăng.'],hint:'Đường khác:Thử bước 15 và ga tối đa 4.'
},
{
id:'S039',bg:'ben-cang',positions:[[-145,0],[160,-115],[0,70],[0,-70]],sizes:[24,21,58,58],pen:true,vars:['Trên','Dưới','Bờ'],
guide:'Kéo hai phao lên/xuống để nối thành dải nước, giữ phao trên cao hơn phao dưới. Kéo thuyền về vị trí muốn đến: thuyền đi theo chuột nhưng bị chặn ở hai bờ, báo Trên/Dưới nếu bỏ ra ngoài. Bấm cờ xanh thử lại.',
scripts:[
[2,['flag'],S('Trên',70),S('Dưới',-70),S('Bờ','Trong'),['go',0,70],['send','Vẽ']],
[3,['flag'],['go',0,-70]],
[2,['click'],['until',not(['pressed']),[['if',G(['my'],A(V('Dưới'),20)),[S('Trên',['my']),['go',0,V('Trên')]]]]],['send','Vẽ']],
[3,['click'],['until',not(['pressed']),[['if',L(['my'],M(V('Trên'),20)),[S('Dưới',['my']),['go',0,V('Dưới')]]]]],['send','Vẽ']],
[0,['flag'],['go',-145,0]],
[0,['click'],['until',not(['pressed']),[['x',['mx']],['either',G(['my'],V('Trên')),[['sety',V('Trên')],S('Bờ','Trên')],[['either',L(['my'],V('Dưới')),[['sety',V('Dưới')],S('Bờ','Dưới')],[['sety',['my']],S('Bờ','Trong')]]]]]],['say',V('Bờ')]],
[0,['receive','Vẽ'],['if',G(['height'],V('Trên')),[['sety',V('Trên')]]],['if',L(['height'],V('Dưới')),[['sety',V('Dưới')]]]],
[1,['receive','Vẽ'],['clear'],['penColor','#164e7b'],['width',3],['go',-210,V('Trên')],['down'],['go',210,V('Trên')],['up'],['go',-210,V('Dưới')],['down'],['go',210,V('Dưới')],['up']]
],
gestures:[T([{drag:[[-145,0],[-100,55],[-60,115]],startActor:0}],{Trên:70,Dưới:-70,Bờ:'Trên',x:-60,y:70,penLength:840}),T([{drag:[[-145,0],[-100,-50],[-60,-120]],startActor:0}],{Bờ:'Dưới',x:-60,y:-70,penLength:840}),T([{drag:[[0,70],[0,85],[0,100]],startActor:2},{drag:[[-145,0],[-100,60],[-60,85]],startActor:0}],{Trên:100,Bờ:'Trong',y:85,thirdY:100,penLength:840}),T([{drag:[[0,-70],[0,-30],[0,-20]],startActor:3},{drag:[[-145,0],[-100,-40],[-60,-80]],startActor:0}],{Dưới:-20,Bờ:'Dưới',y:-20,penLength:840}),T([{drag:[[-145,0],[-100,-30],[-60,-50]],startActor:0},{drag:[[0,-70],[0,-40],[0,-20]],startActor:3}],{Dưới:-20,x:-60,y:-20,penLength:840})],
bug:s=>bad(s,r=>r[0]==='sety'&&r[1]?.[1]==='Trên',['sety',['my']]),criteria:['Phao trên/dưới kéo thật, không cho chồng bờ','Hai nét bút theo hai phao; thuyền chặn y trong dải','Báo đúng hướng vượt và thử dải mới','Tràn bờ · không chặn trên','Dùng y chuột thay y phao trên.'],hint:'An toàn hơn:Cộng 10 vào bờ dưới, trừ 10 khỏi bờ trên.',printCompact:true
},
{
id:'S046',bg:'duong-pho',positions:[[-170,-60],[0,105],[-55,10],[55,10],[165,10]],sizes:[24,35,55,55,55],layers:[5,4,1,2,3],vars:['Giờ đi','Đến','Trễ','Phút/chặng','i','Bận','Phút'],hiddenVars:['i','Bận','Phút'],lists:{Dãy:[],Giờ:[0,3,7,-2]},visibleLists:{Dãy:[300,10,174,114]},
guide:'Lịch đến ba trạm là phút 10,20,30. Bấm Đồng hồ đổi giờ rời bến 0,3,7 hoặc -2 (sớm 2 phút). Bấm Xe bắt đầu: mỗi chặng bình thường 10 phút; nếu muộn được bù tối đa 2 phút/chặng. Xe đi nhanh/chậm thật, ghi từng phút đến / số phút lệch lịch và báo sớm/muộn; không chồng chuyến.',
scripts:[
[1,['flag'],S('Giờ đi',0),S('Đến',0),S('Trễ',0),S('Phút/chặng',0),S('Bận',0),S('Phút',1),['wipe','Dãy']],
[1,['click'],['if',E(V('Bận'),0),[S('Phút',A(1,['mod',V('Phút'),4])),S('Giờ đi',I(V('Phút'),'Giờ'))]]],
[0,['click'],['if',E(V('Bận'),0),[S('Bận',1),['send','Chuyến'],S('Bận',0)]]],
[0,['receive','Chuyến'],['go',-170,-60],S('Đến',V('Giờ đi')),S('i',0),['wipe','Dãy'],['send','Trạm'],['repeat',3,[S('Trễ',M(V('Đến'),X(10,V('i')))),S('Phút/chặng',10),['if',G(V('Trễ'),0),[S('Phút/chặng',M(10,V('Trễ'))),['if',L(V('Phút/chặng'),8),[S('Phút/chặng',8)]]]],C('i',1),['glide',['/',V('Phút/chặng'),10],A(-165,X(V('i'),110)),-60],C('Đến',V('Phút/chặng')),['push',J(J(J(J(V('i'),': '),V('Đến')),' / '),M(V('Đến'),X(10,V('i')))),'Dãy'],['send','Trạm']]],S('Trễ',M(V('Đến'),30)),['either',L(V('Trễ'),0),[['say',J('Sớm ',abs(V('Trễ')))]],[['say',J('Trễ ',V('Trễ'))]]]],
[2,['receive','Trạm'],['either',E(V('i'),1),[['effect','brightness',30]],[['effect','brightness',0]]]],
[3,['receive','Trạm'],['either',E(V('i'),2),[['effect','brightness',30]],[['effect','brightness',0]]]],
[4,['receive','Trạm'],['either',E(V('i'),3),[['effect','brightness',30]],[['effect','brightness',0]]]]
],
gestures:[T([H(1),H(0),D(4.5)],{'Giờ đi':3,Đến:30,Trễ:0,x:165,list:'1: 11 / 1,2: 20 / 0,3: 30 / 0'}),T([H(0),D(4.5)],{'Giờ đi':0,Đến:30,Trễ:0,list:'1: 10 / 0,2: 20 / 0,3: 30 / 0'}),T([H(1),H(1),H(0),D(4.5)],{'Giờ đi':7,Đến:31,Trễ:1,list:'1: 15 / 5,2: 23 / 3,3: 31 / 1'}),T([H(1),H(1),H(1),H(0),D(4.5)],{'Giờ đi':-2,Đến:28,Trễ:-2,list:'1: 8 / -2,2: 18 / -2,3: 28 / -2',say:'Sớm 2'})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Phút/chặng'&&r[2]===8,S('Phút/chặng',6)),criteria:['Chọn mốc giờ rời bến, mỗi lần chạy xóa bảng cũ','Tính trễ từng trạm và bù tối đa hai phút','Xe thật đến từng trạm, thời gian lướt theo phút/chặng','Bù quá mức · 6 phút','Giảm chặng tối thiểu 8 xuống 6.'],hint:'Khảo sát:Đổi mức bù tối đa thành một phút rồi so bốn lịch.',printCompact:true
},
{
id:'S077',bg:'dong-co',positions:[[-75,-30],[135,15],[0,-100],[-75,45]],sizes:[32,30,68,62],layers:[2,4,3,5],vars:['Cây','Ong','Đủ'],
guide:'Bấm Mầm cây hứa bén rễ, Ong hứa tìm phấn. Mỗi bạn chọn xong một lần, bấm Giọt nước chỉ tưới khi cả hai lời hứa xong. Khi đủ, hoa hiện trên cây; bấm lại không tưới hai lần.',
scripts:[
[2,['flag'],S('Cây',0),S('Ong',0),S('Đủ',0),['show'],['go',0,-100]],
[0,['flag'],['wear','Một']],
[0,['click'],['if',E(V('Đủ'),0),[S('Cây',1),['say','Đã bén rễ']]]],
[1,['click'],['if',E(V('Đủ'),0),[S('Ong',1),['say','Đã tìm phấn']]]],
[2,['click'],['if',and(E(A(V('Cây'),V('Ong')),2),E(V('Đủ'),0)),[S('Đủ',1),['send','Nở'],['glide',.4,-75,-30],['hide']]]],
[0,['receive','Nở'],['wear','Hai'],['say','']],
[3,['flag'],['hide'],['wear','Hai']],
[3,['receive','Nở'],['show']],
[1,['receive','Nở'],['say','Cùng giữ lời']]
],
gestures:[T([H(0),H(2)],{Cây:1,Ong:0,Đủ:0,wear:1,thirdVisible:1,fourthVisible:0}),T([H(1),H(0),H(2),D(.8)],{Cây:1,Ong:1,Đủ:1,wear:2,thirdVisible:0,fourthVisible:1}),T([H(0),H(0),H(1),H(2),D(.8)],{Đủ:1,wear:2,thirdVisible:0,fourthVisible:1}),T([H(2)],{Đủ:0,wear:1,fourthVisible:0})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[0]==='+'&&r[2]===2,E(A(V('Cây'),V('Ong')),1),'condition'),criteria:['Mỗi bạn có biến lời hứa riêng','Chỉ đủ cả hai mới cho tưới, không tính lặp','Giọt lướt tới cây rồi biến mất, hoa hiện thật','Tưới sớm · thiếu một bạn','So tổng hai lời hứa bằng 1.'],hint:'Thêm bạn:Thêm một lời hứa và sửa tổng cần đủ 3.'
},
{
id:'S078',bg:'lop-hoc',positions:[[-150,15],[145,-65],[0,-95]],sizes:[30,27,75],vars:['Trang','i','Thiếu','Báo'],hiddenVars:['i'],lists:{Dãy:[1,2,4,5]},visibleLists:{Dãy:[320,10,145,170]},
guide:'Sách có 1,2,4,5. Bấm Bạn nhỏ lật từng trang, kiểm nếu trang kế không bằng trang trước +1 thì dừng và báo số thiếu. Bấm Cú để điền đoạn còn thiếu vào đúng vị trí, rồi lật hết. Cờ xanh phục hồi sách thiếu ban đầu.',
scripts:[
[2,['flag'],S('Trang',1),S('i',1),S('Thiếu',0),S('Báo','Trang 1'),['wipe','Dãy'],['push',1,'Dãy'],['push',2,'Dãy'],['push',4,'Dãy'],['push',5,'Dãy'],['wear','Một']],
[1,['click'],['if',and(E(V('Thiếu'),0),L(V('i'),['length','Dãy'])),[['either',E(I(A(V('i'),1),'Dãy'),A(V('Trang'),1)),[C('i',1),S('Trang',I(V('i'),'Dãy')),S('Báo',J('Trang ',V('Trang')))],[S('Thiếu',A(V('Trang'),1)),S('Báo',J('Thiếu ',V('Thiếu')))]]]],['send','Trang']],
[0,['click'],['if',G(V('Thiếu'),0),[['insert',V('Thiếu'),A(1,V('i')),'Dãy'],S('Thiếu',0),S('Báo','Đã chèn'),['send','Trang']]]],
[2,['receive','Trang'],['wear','Hai'],['say',V('Báo')]]
],
gestures:[T([H(1),H(1),H(0),H(1)],{Trang:3,Thiếu:0,list:'1,2,3,4,5',Báo:'Trang 3'}),T([H(1),H(1),H(1)],{Trang:2,Thiếu:3,list:'1,2,4,5',Báo:'Thiếu 3'}),T([H(0),H(1)],{Trang:2,Thiếu:0,list:'1,2,4,5'}),T([H(1),H(1),H(0),H(1),H(1),H(1),H(1)],{Trang:5,Thiếu:0,list:'1,2,3,4,5'})],
bug:s=>bad(s,r=>r[0]==='insert',['insert',V('Thiếu'),V('i'),'Dãy']),criteria:['Lật từng mục thật trong danh sách trang','Kiểm số kế, dừng tại lỗ hổng và ghi số thiếu','Chèn đúng vị trí, đọc lại không nhảy đoạn','Chèn nhầm · trước trang hiện tại','Chèn tại i thay vì i+1.'],hint:'Sách dài:Thử danh sách 1,2,3,5,6 và phát hiện thiếu 4.'
},
{
id:'S089',bg:'nha-ga',positions:[[-150,-55],[0,100],[0,-55],[150,10]],sizes:[32,40,65,70],vars:['Còn','Cách','Đến','Bận','Phút'],hiddenVars:['Bận','Phút'],guide:'Tàu rời ga sau 4, 5 hoặc 7 phút (bấm Đồng hồ đổi). Bấm Trạm nghỉ để chờ xe 4 phút rồi đi xe 2 phút; bấm Bạn nhỏ để đi bộ 5 phút. Khi tới ga so với thời gian còn; đúng giờ vẫn kịp. Bấm lại sau chuyến để thử cách khác; 1 phút mô phỏng là 0,3 giây.',
scripts:[
[1,['flag'],S('Còn',4),S('Cách','Chưa'),S('Đến',0),S('Bận',0),S('Phút',0)],
[1,['click'],['if',E(V('Bận'),0),[S('Phút',A(1,['mod',V('Phút'),3])),S('Còn',I(V('Phút'),'Giờ')),['say',J('Còn ',V('Còn'))]]]],
[0,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Cách','Đi bộ'),['send','Tới'],S('Bận',0)]]],
[2,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Cách','Chờ xe'),['send','Tới'],S('Bận',0)]]],
[0,['receive','Tới'],['go',-150,-55],S('Đến',0),['either',E(V('Cách'),'Đi bộ'),[['glide',1.5,150,-55],S('Đến',5)],[['wait',1.2],['glide',.6,150,-55],S('Đến',6)]],['send','Ga']],
[3,['flag'],['wear','Một']],
[3,['receive','Ga'],['either',G(V('Đến'),V('Còn')),[['wear','Ba'],['say','Lỡ chuyến']],[['wear','Hai'],['say','Kịp chuyến']]]]
],
lists:{Giờ:[5,7,4]},
gestures:[T([H(1),H(0),D(2.2)],{Còn:5,Cách:'Đi bộ',Đến:5,x:150,say:'Kịp chuyến',fourthWear:2}),T([H(2),D(2.4)],{Còn:4,Cách:'Chờ xe',Đến:6,say:'Lỡ chuyến',fourthWear:3}),T([H(1),H(1),H(2),D(2.4)],{Còn:7,Đến:6,say:'Kịp chuyến',fourthWear:2})],
bug:s=>bad(s,r=>r[0]==='>'&&r[1]?.[1]==='Đến',not(L(V('Đến'),V('Còn'))),'condition'),criteria:['Chọn thời gian còn và cách đi, không chạy chồng','Chờ/đi thật khác nhịp, đúng tổng phút','Đến đúng hạn được tính kịp, báo rõ cách đi','Lỡ dù đúng giờ · điều kiện quá chặt','Đổi lớn hơn thành không nhỏ hơn.'],hint:'Điều chỉnh:Thêm phương án xe đạp 4 phút.'
},
{
id:'S090',bg:'san-truong',positions:[[-135,5],[135,5],[0,-90],[0,125]],sizes:[30,30,70,60],vars:['Người','Sự việc','A','B','Biết'],lists:{Dãy:[]},visibleLists:{Dãy:[300,5,174,118]},hiddenVars:['A','B'],
guide:'Cùng một sự việc: lá thư rơi cạnh cờ. Bấm Bạn nhỏ kể từ phía trái, Bạn đồng hành kể từ phía phải; mỗi người chỉ thấy một phần (vết chân hoặc gió). Bấm Cờ đổi sự việc giữa lá thư rơi và lá thư được đặt. Bấm Lá thư khi cả hai đã kể để ghép lời, phân biệt điều quan sát và kết luận.',
scripts:[
[2,['flag'],S('Người','Chưa'),S('Sự việc',1),S('A',0),S('B',0),S('Biết','Chưa đủ'),['wipe','Dãy'],['wear','Một']],
[3,['click'],S('Sự việc',M(3,V('Sự việc'))),S('A',0),S('B',0),S('Biết','Chưa đủ'),['wipe','Dãy'],['send','Cảnh']],
[2,['receive','Cảnh'],['either',E(V('Sự việc'),1),[['go',0,-90],['wear','Một']],[['go',0,-15],['wear','Hai']]]],
[0,['receive','Cảnh'],['say','']],
[1,['receive','Cảnh'],['say','']],
[0,['click'],S('Người','Trái'),S('A',1),['either',E(V('Sự việc'),1),[['say','Thấy vết chân']],[['say','Thấy bạn đi xa']]]],
[1,['click'],S('Người','Phải'),S('B',1),['either',E(V('Sự việc'),1),[['say','Thấy gió mạnh']],[['say','Thấy thư trên bàn']]]],
[2,['click'],['wipe','Dãy'],['either',E(A(V('A'),V('B')),2),[S('Biết','Đủ hai phía'),['either',E(V('Sự việc'),1),[['push','Trái: vết chân','Dãy'],['push','Phải: gió mạnh','Dãy'],['push','Chưa rõ ai làm rơi','Dãy']],[['push','Trái: bạn đi xa','Dãy'],['push','Phải: thư trên bàn','Dãy'],['push','Chưa rõ ai đặt','Dãy']]]],[S('Biết','Chưa đủ')]]]
],
gestures:[T([H(0),H(2)],{'Sự việc':1,A:1,B:0,Biết:'Chưa đủ',list:''}),T([H(1),H(0),H(2)],{Người:'Trái',Biết:'Đủ hai phía',list:'Trái: vết chân,Phải: gió mạnh,Chưa rõ ai làm rơi'}),T([H(0),H(1),H(3),H(1),H(0),H(2)],{'Sự việc':2,thirdY:-15,Biết:'Đủ hai phía',list:'Trái: bạn đi xa,Phải: thư trên bàn,Chưa rõ ai đặt'})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[0]==='+'&&r[2]===2,E(A(V('A'),V('B')),1),'condition'),criteria:['Hai nhân vật kể từ hai góc riêng, giữ cùng sự việc','Chỉ ghép khi cả hai đã kể; đổi sự việc xóa trạng thái cũ','Lá thư đổi vị trí thật; bảng giữ hai quan sát, không kết luận thiếu căn cứ','Kể thiếu · ghép khi chỉ một người','So tổng lời kể bằng 1.'],hint:'Thêm góc nhìn:Thêm người ở giữa, chỉ ghép khi cả ba đã kể.',printCompact:true
},
{
id:'S091',bg:'lop-hoc',positions:[[-145,-5],[0,-95],[205,-95],[0,20],[145,20]],sizes:[30,28,50,65,65],vars:['Sáng','Phòng','Báo','i','Đến'],hiddenVars:['i'],lists:{Dãy:[0,0,0]},visibleLists:{Dãy:[315,4,150,114]},
guide:'Ba phòng A/B/C, bấm từng đèn bật/tắt, chỉ tối đa 2 đèn sáng. Cú đi từ trái qua giữa rồi tới phải; bấm Cú để sang phòng kế nếu đèn phòng đó sáng. Cửa trăng mở khi Cú đã đến đủ 3 phòng. Muốn bật đèn thứ ba phải tắt một đèn trước.',
scripts:[
[1,['flag'],['back','Đêm'],S('Sáng',0),S('Phòng',0),S('Đến',0),S('Báo','Bật đèn'),['wipe','Dãy'],['repeat',3,[['push',0,'Dãy']]],['go',-180,-95],['send','Đèn'],['send','Ra']],
[0,['click'],S('i',1),['send','Đổi']],
[3,['click'],S('i',2),['send','Đổi']],
[4,['click'],S('i',3),['send','Đổi']],
[2,['receive','Đổi'],['either',E(I(V('i'),'Dãy'),1),[['replace',V('i'),0,'Dãy'],C('Sáng',-1),S('Báo','Đã tắt')],[['either',L(V('Sáng'),2),[['replace',V('i'),1,'Dãy'],C('Sáng',1),S('Báo','Đã bật')],[S('Báo','Hết điện')]]]],['send','Đèn']],
[0,['receive','Đèn'],['effect','brightness',M(X(60,I(1,'Dãy')),35)]],
[3,['receive','Đèn'],['effect','brightness',M(X(60,I(2,'Dãy')),35)]],
[4,['receive','Đèn'],['effect','brightness',M(X(60,I(3,'Dãy')),35)]],
[1,['click'],['if',L(V('Phòng'),3),[['either',E(I(A(1,V('Phòng')),'Dãy'),1),[C('Phòng',1),['go',A(-290,X(145,V('Phòng'))),-95],S('Báo','Đi tiếp'),['if',E(V('Phòng'),3),[S('Đến',1),['send','Ra']]]],[S('Báo','Phòng tối')]]]]],
[2,['receive','Ra'],['either',E(V('Đến'),1),[['wear','Hai'],['say','Ra an toàn']],[['wear','Một'],['say','']]]]
],
gestures:[T([H(0),H(3),H(4)],{back:2,Sáng:2,Báo:'Hết điện',list:'1,1,0',Đến:0,brightness:25,bookBrightness:25,fifthBrightness:-35}),T([H(1)],{back:2,Phòng:0,Báo:'Phòng tối',Đến:0}),T([H(0),H(3),H(1),H(1),H(0),H(4),H(1)],{back:2,Sáng:2,Phòng:3,Đến:1,list:'0,1,1',other:145,brightness:-35,bookBrightness:25,fifthBrightness:25,thirdWear:2,say:'Ra an toàn'})],
bug:s=>bad(s,r=>r[0]==='<'&&r[1]?.[1]==='Sáng'&&r[2]===2,L(V('Sáng'),3),'condition'),criteria:['Mỗi công tắc lưu trạng thái phòng riêng, sáng tối trực quan','Chặn bật thứ 3, tắt một rồi mới bật được','Cú đi theo thứ tự chỉ qua phòng sáng, tới cửa mới mở','Quá điện · ba đèn','Đổi giới hạn 2 thành 3.'],hint:'Đổi giới hạn:Cho phép chỉ bật một phòng một lúc.',printCompact:true
}
];
};
