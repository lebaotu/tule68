module.exports=({V,E,L,G,A,M,X,abs,J,S,C,I,H,T,D,P,findPath})=>{
const bad=(s,p,w,kind='variable')=>({path:findPath(s,p),kind,wrong:w});
const and=(a,b)=>['và',a,b],not=a=>['not',a],or=(a,b)=>['hoặc',a,b],mod=(a,b)=>['mod',a,b];
const drag=(actor,from,to)=>({drag:[from,[(from[0]+to[0])/2,(from[1]+to[1])/2],to],startActor:actor});
return [
{
id:'S041',bg:'san-truong',altBg:'thanh-pho-dem',positions:[[-100,-15],[100,-15],[-100,65],[0,-135]],sizes:[27,27,100,100],layers:[4,4,5,3],vars:['Giữ','Lượt','Bận'],hiddenVars:['Bận'],guide:'Bóng ở người bên trái. Bấm Chuyền: bóng chuyền sang người bên phải, người vừa chuyền chạy vòng phía sau; người nhận đổi sang trái cùng bóng. Chỉ chuyền tiếp khi hết lượt. Sau đúng ba lần đổi sân sang đêm; cờ xanh làm lại.',
scripts:[
[0,['flag'],['go',-100,-15]],[1,['flag'],['go',100,-15]],
[2,['flag'],['back','Ngày'],['go',-100,65],S('Giữ',1),S('Lượt',0),S('Bận',0)],
[3,['click'],['if',E(V('Bận'),0),[['send','Chuyền']]]],
[2,['receive','Chuyền'],['if',E(V('Bận'),0),[S('Bận',1),['glide',.35,100,65],['send','Đổi bên'],['glide',.35,-100,65],S('Giữ',M(3,V('Giữ'))),C('Lượt',1),['if',E(V('Lượt'),3),[['back','Đêm']]],S('Bận',0)]]],
[0,['receive','Đổi bên'],['either',E(V('Giữ'),1),[['glide',.2,-100,-85],['glide',.35,100,-85],['glide',.2,100,-15]],[['wait',.2],['glide',.35,-100,-15]]]],
[1,['receive','Đổi bên'],['either',E(V('Giữ'),2),[['glide',.2,-100,-85],['glide',.35,100,-85],['glide',.2,100,-15]],[['wait',.2],['glide',.35,-100,-15]]]]
],gestures:[T([H(3),D(1.9)],{Giữ:2,Lượt:1,x:100,other:-100,thirdX:-100,Bận:0,back:1}),T([H(3),D(1.9),H(3),D(1.9)],{Giữ:1,Lượt:2,x:-100,other:100,thirdX:-100,back:1}),T([H(3),D(1.9),H(3),D(1.9),H(3),D(1.9)],{Giữ:2,Lượt:3,x:100,other:-100,thirdX:-100,back:2})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Giữ'&&Array.isArray(r[2]),S('Giữ',1)),criteria:['Chuyền bóng từ trái sang phải','Người chuyền chạy vòng sau, người nhận đổi vị trí','Luân phiên đúng người giữ và đổi sân sau 3 lượt','Không đổi người giữ','Gán Giữ=1 thay vì 3−Giữ.'],hint:'Bốn lượt:Thử đổi sân ở lượt 4.',printCompact:true
},
{
id:'S042',bg:'san-truong',positions:[[-140,-60],[184,-125],[20,25],[80,60]],sizes:[23,26,55,100],layers:[5,3,1,4],pen:true,vars:['Rộng','Cao','Chu vi','Giây','GX','GY','Bận'],hiddenVars:['GX','GY','Bận'],varPositions:{Rộng:[6,6],Cao:[135,6],'Chu vi':[6,34],Giây:[135,34]},guide:'Góc trái dưới cố định (−140,−60). Kéo mốc góc phải trên trong vùng x=0..140, y=20..100, sau khi thả tính rộng và cao. Bấm Rô-bốt: xe vẽ sát bốn cạnh với tốc độ 200 bước/giây. Giây là thời gian tính theo độ dài, xe trở về đầu.',
scripts:[
[3,['flag'],['go',80,60],S('GX',80),S('GY',60),S('Rộng',220),S('Cao',120),S('Bận',0)],
[3,['click'],['if',E(V('Bận'),0),[['until',not(['pressed']),[['goMouse','_mouse_']]],S('GX',['pos']),S('GY',['height']),['if',L(V('GX'),0),[S('GX',0)]],['if',G(V('GX'),140),[S('GX',140)]],['if',L(V('GY'),20),[S('GY',20)]],['if',G(V('GY'),100),[S('GY',100)]],['go',V('GX'),V('GY')],S('Rộng',A(V('GX'),140)),S('Cao',A(V('GY'),60))]]],
[1,['click'],['if',E(V('Bận'),0),[S('Bận',1),['send','Vòng'],S('Bận',0)]]],
[0,['receive','Vòng'],['clear'],['up'],['go',-140,-60],['width',4],['penColor','#2b9b91'],['down'],['glide',['/',V('Rộng'),200],V('GX'),-60],['glide',['/',V('Cao'),200],V('GX'),V('GY')],['glide',['/',V('Rộng'),200],-140,V('GY')],['glide',['/',V('Cao'),200],-140,-60],['up'],S('Chu vi',X(2,A(V('Rộng'),V('Cao')))),S('Giây',['/',V('Chu vi'),200])]
],gestures:[T([drag(3,[80,60],[40,40]),H(1),D(4)],{Rộng:180,Cao:100,'Chu vi':560,Giây:2.8,x:-140,y:-60,penLength:560,fourthX:40,fourthY:40}),T([H(1),D(4.5)],{Rộng:220,Cao:120,'Chu vi':680,Giây:3.4,penLength:680,x:-140}),T([drag(3,[80,60],[180,130]),H(1),D(5.2)],{Rộng:280,Cao:160,'Chu vi':880,Giây:4.4,penLength:880,fourthX:140,fourthY:100})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Chu vi',S('Chu vi',A(V('Rộng'),V('Cao')))),criteria:['Kéo mốc và kẹp tọa độ','Xe thực đi 4 cạnh, độ dài theo mốc','Tính chu vi và thời gian đúng, khép kín','Chu vi thiếu hai cạnh','Bỏ nhân 2 khi tính chu vi.'],hint:'Xe nhanh:Thử tốc độ 250 bước/giây.',printCompact:true
},
{
id:'S048',bg:'ao-sen',positions:[[-185,-65],[185,-125],[0,10],[180,65],[0,-135]],sizes:[24,25,100,85,100],layers:[5,4,1,2,4],pen:true,vars:['Chọn','Đang ở','Đã ghé','Bỏ sót','Bận','Đích'],hiddenVars:['Bận','Chọn'],lists:{Dãy:[],XX:[-120,0,120]},visibleLists:{Dãy:[6,6,115,92]},varPositions:{'Đang ở':[140,6],'Đã ghé':[140,34],'Bỏ sót':[260,34],Đích:[260,6]},guide:'Bấm một trong ba lá trên bảng sen A/B/C. Ếch nhảy đến lá chưa ghé; khi rời lá trước vẽ dấu xanh sẫm nghĩa là lá chìm, không thể ghé lại. Bấm Bến để thử lên bờ: phải đủ cả 3 lá, thiếu thì báo số bỏ sót và vẫn ở ao. Cá hoặc Xóa mở lượt mới.',
scripts:[
[1,['flag'],['send','Mới']],[1,['click'],['if',E(V('Bận'),0),[['send','Mới']]]],[4,['click'],['if',E(V('Bận'),0),[['send','Mới']]]],
[0,['receive','Mới'],['clear'],['up'],['go',-185,-65],S('Đang ở',0),S('Đã ghé',0),S('Bỏ sót',3),S('Đích','Chờ'),S('Bận',0),['wipe','Dãy']],
[2,['click'],['if',and(E(V('Bận'),0),not(E(V('Đích'),'Ra bờ'))),[S('Chọn',A(2,['round',['/', ['mx'],120]])),['if',not(['contains',V('Chọn'),'Dãy']),[S('Bận',1),['send','Nhảy'],S('Bận',0)]]]]],
[0,['receive','Nhảy'],['if',G(V('Đang ở'),0),[['up'],['go',M(I(V('Đang ở'),'XX'),23),10],['penColor','#2f657b'],['width',34],['down'],['dx',46],['up'],['go',I(V('Đang ở'),'XX'),10]]],['glide',.4,I(V('Chọn'),'XX'),10],S('Đang ở',V('Chọn')),['push',V('Chọn'),'Dãy'],C('Đã ghé',1),S('Bỏ sót',M(3,V('Đã ghé'))),S('Đích','Ở ao')],
[3,['click'],['if',and(E(V('Bận'),0),not(E(V('Đích'),'Ra bờ'))),[S('Bận',1),['send','Ra'],S('Bận',0)]]],
[0,['receive','Ra'],['either',E(V('Đã ghé'),3),[['glide',.4,180,65],S('Đích','Ra bờ'),['say','Đủ ba lá!']],[S('Đích','Thiếu'),['say',J('Thiếu ',V('Bỏ sót'))]]]]
],gestures:[T([P(0,10,'Bảng sen'),D(.7),P(-120,10,'Bảng sen'),D(.7),P(120,10,'Bảng sen'),D(.7),H(3),D(.8)],{'Đã ghé':3,'Bỏ sót':0,'Đích':'Ra bờ',list:'2,1,3',lines:2,penLength:92,x:180,y:65,say:'Đủ ba lá!'}),T([P(-120,10,'Bảng sen'),D(.7),P(120,10,'Bảng sen'),D(.7),P(-120,10,'Bảng sen'),D(.7),H(3),D(.4)],{'Đã ghé':2,'Bỏ sót':1,'Đích':'Thiếu',list:'1,3',lines:1,x:120,say:'Thiếu 1'}),T([H(3),D(.4)],{'Đã ghé':0,'Bỏ sót':3,'Đích':'Thiếu',list:'',lines:0,x:-185}),T([P(120,10,'Bảng sen'),D(.7),H(4)],{'Đã ghé':0,'Bỏ sót':3,list:'',lines:0,x:-185})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Đã ghé',E(V('Đã ghé'),2),'condition'),criteria:['Chọn lá đầu và đường tiếp theo','Đánh dấu lá đã rời, không ghé trùng','Chỉ ra bờ khi đủ ba lá; báo số bỏ sót','Ra bờ khi mới ghé 2','Đổi điều kiện Đã ghé=3 thành 2.'],hint:'Bốn lá:Thêm lá và số yêu cầu.',printCompact:true
},
{
id:'S049',bg:'san-truong',positions:[[-180,-130],[180,-130],[-146,-70],[-120,45],[0,45],[120,45]],sizes:[25,25,100,100,100,100],layers:[3,3,5,2,2,2],pen:true,vars:['Gió1','Gió2','Gió3','Đà','Nhịp','Gió','Cao','Bận','Dừng'],hiddenVars:['Bận','Gió','Cao'],lists:{Dãy:[],Cao:[60,40,20]},visibleLists:{Dãy:[6,6,132,90]},varPositions:{Gió1:[160,6],Gió2:[260,6],Gió3:[360,6],Đà:[160,34],Nhịp:[260,34],Dừng:[360,34]},guide:'Ba thẻ gió chọn −2/0/+2 cho từng lần nảy. Bấm Bạn nhỏ thả bóng từ x=-146, đà đầu 24. Mỗi chặng cộng gió vào đà; bóng lướt lên theo độ cao 60,40,20 rồi xuống đất, mỗi nửa chặng dịch Đà bước. Chạm đất ghi x, vẽ dấu, giảm đà còn một nửa (làm tròn); sau 3 chặng dừng. Cờ xanh đặt lại ba gió và vị trí. Chờ hết lượt mới đổi gió.',
scripts:[
[1,['flag'],['send','Mới']],
[2,['receive','Mới'],['clear'],['up'],['go',-146,-70],S('Gió1',0),S('Gió2',0),S('Gió3',0),S('Đà',24),S('Nhịp',0),S('Dừng',0),S('Bận',0),['wipe','Dãy']],
[3,['click'],['if',E(V('Bận'),0),[S('Gió1',M(mod(A(V('Gió1'),4),6),2)),['nextCostume']]]],
[4,['click'],['if',E(V('Bận'),0),[S('Gió2',M(mod(A(V('Gió2'),4),6),2)),['nextCostume']]]],
[5,['click'],['if',E(V('Bận'),0),[S('Gió3',M(mod(A(V('Gió3'),4),6),2)),['nextCostume']]]],
[0,['click'],['if',E(V('Bận'),0),[S('Bận',1),['send','Nảy'],S('Bận',0)]]],
[3,['receive','Mới'],['wear','Một']],[4,['receive','Mới'],['wear','Một']],[5,['receive','Mới'],['wear','Một']],
[2,['receive','Nảy'],['clear'],['up'],['go',-146,-70],S('Đà',24),S('Nhịp',0),['wipe','Dãy'],['repeat',3,[C('Nhịp',1),['either',E(V('Nhịp'),1),[S('Gió',V('Gió1'))],[['either',E(V('Nhịp'),2),[S('Gió',V('Gió2'))],[S('Gió',V('Gió3'))]]]],C('Đà',V('Gió')),S('Cao',I(V('Nhịp'),'Cao')),['glide',.28,A(['pos'],V('Đà')),A(-70,V('Cao'))],['glide',.28,A(['pos'],V('Đà')),-70],['push',['pos'],'Dãy'],['width',4],['penColor','#d59435'],['down'],['dy',-8],['up'],['dy',8],S('Đà',['round',['/',V('Đà'),2]])]],S('Dừng',['pos']),['say',J('Dừng ',V('Dừng'))]]
],gestures:[T([H(3),H(4),H(5),H(0),D(2.8)],{Gió1:2,Gió2:2,Gió3:2,Nhịp:3,Dừng:-44,thirdX:-44,thirdY:-70,list:'-94,-64,-44',lines:3,penLength:24}),T([H(0),D(2.8)],{Gió1:0,Gió2:0,Gió3:0,Dừng:-62,list:'-98,-74,-62',thirdX:-62}),T([H(3),H(3),H(4),H(4),H(5),H(5),H(0),D(2.8)],{Gió1:-2,Gió2:-2,Gió3:-2,Dừng:-78,list:'-102,-84,-78',thirdX:-78})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Đà'&&r[2]?.[0]==='round',S('Đà',V('Đà'))),criteria:['Chọn gió từng lần nảy','Cộng gió, lướt lên/xuống theo cao rồi giảm đà','Ghi ba điểm nảy và điểm dừng','Không giảm đà sau chạm đất','Gán Đà bằng chính Đà thay vì chia 2.'],hint:'Gió đổi:Thử chỉ gió chặng 2.',printCompact:true
},
{
id:'S050',bg:'duong-pho',positions:[[-100,-70],[180,-125],[-100,-30],[-120,-130],[10,-130],[180,100]],sizes:[24,24,48,100,100,100],layers:[5,3,1,3,3,3],pen:true,vars:['Hướng','Dài','DX','DY','NX','NY','i','Bận','Đã về'],hiddenVars:['DX','DY','NX','NY','i','Bận'],lists:{Dãy:[],XX:[],YY:[],HX:[1,0,-1,0],HY:[0,1,0,-1]},visibleLists:{Dãy:[6,6,135,95]},varPositions:{Hướng:[155,6],Dài:[280,6],'Đã về':[155,34]},guide:'Chọn hướng 1 phải, 2 lên, 3 trái, 4 xuống và độ dài 40/80. Bấm Rô-bốt đi từng đoạn, chỉ nhận điểm cuối trong vùng x±180, y±100. Ghi véc-tơ x/y và mã hướng:độ dài. Bấm Bạn nhỏ: đọc danh sách từ cuối về đầu, đổi dấu cả hai véc-tơ để lần theo đường cũ về trường. Nút Mới xóa.',
scripts:[
[5,['flag'],['send','Mới']],[5,['click'],['if',E(V('Bận'),0),[['send','Mới']]]],
[0,['receive','Mới'],['clear'],['up'],['go',-100,-70],S('Hướng',1),S('Dài',40),S('Bận',0),S('Đã về',0),['wipe','Dãy'],['wipe','XX'],['wipe','YY']],
[3,['receive','Mới'],['wear','Một']],[4,['receive','Mới'],['wear','Một']],
[3,['click'],['if',E(V('Bận'),0),[S('Hướng',A(1,mod(V('Hướng'),4))),['nextCostume']]]],[4,['click'],['if',E(V('Bận'),0),[S('Dài',M(120,V('Dài'))),['nextCostume']]]],
[0,['click'],['if',and(E(V('Bận'),0),E(V('Đã về'),0)),[S('Bận',1),S('DX',X(V('Dài'),I(V('Hướng'),'HX'))),S('DY',X(V('Dài'),I(V('Hướng'),'HY'))),S('NX',A(['pos'],V('DX'))),S('NY',A(['height'],V('DY'))),['either',and(L(abs(V('NX')),181),L(abs(V('NY')),101)),[['penColor','#2378a0'],['width',4],['down'],['go',V('NX'),V('NY')],['up'],['push',V('DX'),'XX'],['push',V('DY'),'YY'],['push',J(J(V('Hướng'),':'),V('Dài')),'Dãy']],[['say','Ngoài bản đồ']]],S('Bận',0)]]],
[1,['click'],['if',and(E(V('Bận'),0),and(E(V('Đã về'),0),G(['length','Dãy'],0))),[S('Bận',1),['send','Về'],S('Bận',0)]]],
[0,['receive','Về'],S('i',['length','Dãy']),['penColor','#e2a13c'],['width',2],['down'],['repeat',['length','Dãy'],[['glide',.22,M(['pos'],I(V('i'),'XX')),M(['height'],I(V('i'),'YY'))],C('i',-1)]],['up'],S('Đã về',1),['say',J('Về cổng, ',J(['length','Dãy'],' đoạn'))]]
],gestures:[T([H(0),H(3),H(4),H(0),H(3),H(0),H(1),D(1.4)],{'Đã về':1,x:-100,y:-70,list:'1:40,2:80,3:80',penLength:400,say:'Về cổng, 3 đoạn'}),T([H(3),H(3),H(4),H(0),H(0),H(1),D(.8)],{'Đã về':1,x:-100,y:-70,list:'3:80',penLength:160}),T([H(3),H(3),H(3),H(0)],{'Đã về':0,list:'',x:-100,y:-70,lines:0,say:'Ngoài bản đồ'}),T([H(0),H(5)],{'Đã về':0,list:'',x:-100,y:-70,lines:0})],
bug:s=>bad(s,r=>r[0]==='add'&&r[1]==='i'&&r[2]===-1,C('i',1)),criteria:['Chọn hướng và độ dài, chặn bước ngoài bản đồ','Lưu véc-tơ thật từng đoạn và vẽ đường','Đọc ngược danh sách, đổi dấu, về đúng cổng','Đọc sai chiều danh sách','Tăng i thay vì giảm i khi về.'],hint:'Lộ trình dài:Thử 5 đoạn quay ngoặt khác nhau.',printCompact:true
}
,{
id:'S066',bg:'khu-vuon',positions:[[-70,25],[150,-60],[-150,-105]],sizes:[30,26,100],vars:[],guide:'Bấm Bướm đổi một trong ba dáng, cánh lớn dần từ 30% đến 40%, 50% rồi về 30%. Bấm Chim sẻ để đọc cỡ cánh hiện tại. Cờ xanh đưa Bướm về dáng đầu.',
scripts:[
[0,['flag'],['wear','Một'],['size',30]],
[0,['click'],['nextCostume'],['size',A(20,X(10,['costume','number']))]],
[1,['click'],['say',J('Cánh ',['ofX','size','Bướm'])]]
],gestures:[T([H(0),H(1)],{size:40,wear:2,say:'Cánh 40'}),T([H(0),H(0),H(1)],{size:50,wear:3,say:'Cánh 50'}),T([H(0),H(0),H(0),H(1)],{size:30,wear:1,say:'Cánh 30'})],
bug:s=>bad(s,r=>r[0]==='size'&&Array.isArray(r[1]),['size',30]),criteria:['Bấm đổi dáng Bướm','Kích thước theo số trang phục','Chim đọc đúng cỡ hiện tại','Cánh không lớn lên','Luôn đặt kích thước 30.'],hint:'Cánh cực lớn:Thử tăng 15% theo số dáng.'
},
{
id:'S071',bg:'lop-hoc',positions:[[-135,-70],[135,-70],[0,55]],sizes:[30,30,100],vars:['Mặt'],lists:{Lời:['Chào bạn!','Bạn ổn không?','Ồ, vui quá!'],Đáp:['Chào bạn!','Mình ở đây.','Cùng chơi nhé!']},guide:'Bấm mặt nạ đổi ba cảm xúc: vui, buồn, ngạc nhiên. Bấm Bạn nhỏ: đọc đúng lời chào theo nét mặt. Bạn đồng hành trả lời tương ứng. Cờ xanh mở lại mặt vui.',
scripts:[
[2,['flag'],['wear','Một'],S('Mặt',1)],
[2,['click'],['nextCostume'],S('Mặt',['costume','number'])],
[0,['click'],['say',I(V('Mặt'),'Lời')],['wait',.15],['send','Chào']],
[1,['receive','Chào'],['say',I(V('Mặt'),'Đáp')]]
],gestures:[T([H(2),H(0)],{Mặt:2,thirdWear:2,say:'Mình ở đây.'}),T([H(0)],{Mặt:1,thirdWear:1,say:'Chào bạn!'}),T([H(2),H(2),H(0)],{Mặt:3,thirdWear:3,say:'Cùng chơi nhé!'})],
bug:s=>bad(s,r=>r[0]==='say'&&r[1]?.[0]==='item'&&r[1][2]==='Đáp',['say',I(1,'Đáp')]),criteria:['Đổi mặt nạ theo ba trạng thái','Bạn nhỏ chọn lời theo số mặt','Bạn đồng hành đáp lời đúng cảm xúc','Luôn đáp lời vui','Chọn chỉ số 1 cho Đáp.'],hint:'Mặt bình tĩnh:Thêm lời chào và đáp thứ tư.'
},
{
id:'S072',bg:'duoi-bien',positions:[[0,50],[175,-125],[0,110]],sizes:[28,25,90],layers:[4,3,1],vars:['Sâu'],guide:'Giữ kéo Cá xuống theo trục y từ mặt nước y=50. Độ sâu là 50−y, không nhỏ hơn 0; độ sáng giảm một nửa độ sâu (hiệu ứng âm). Bấm Rùa để kiểm: sâu trên 100 thì chỉ còn bóng. Cờ xanh làm mới.',
scripts:[
[0,['flag'],['go',0,50],S('Sâu',0),['effect','brightness',0]],
[0,['click'],['until',not(['pressed']),[['sety',['my']],S('Sâu',M(50,['height'])),['if',L(V('Sâu'),0),[S('Sâu',0)]],['effect','brightness',['/',X(-1,V('Sâu')),2]]]]],
[1,['click'],['either',G(V('Sâu'),100),[['say','Chỉ còn bóng']],[['say','Còn thấy Cá']]]]
],gestures:[T([drag(0,[0,50],[0,-100]),D(.3),H(1)],{Sâu:150,y:-100,brightness:-75,say:'Chỉ còn bóng'}),T([drag(0,[0,50],[0,20]),D(.3),H(1)],{Sâu:30,y:20,brightness:-15,say:'Còn thấy Cá'}),T([drag(0,[0,50],[0,100]),D(.3),H(1)],{Sâu:0,y:100,brightness:0,say:'Còn thấy Cá'})],
bug:s=>bad(s,r=>r[0]==='effect'&&Array.isArray(r[2]),['effect','brightness',0]),criteria:['Kéo Cá thật theo độ sâu','Tính độ sâu không âm, độ sáng giảm theo sâu','Rùa nhận đúng khi sâu trên 100','Độ sáng không thay đổi','Luôn đặt sáng bằng 0.'],hint:'Vùng sâu hơn:Thử ngưỡng 130.'
},
{
id:'S073',bg:'duong-pho',positions:[[-140,-65],[140,0],[0,-130],[140,-55],[140,80]],sizes:[25,30,100,100,100],layers:[4,2,4,5,3],vars:['Cửa'],lists:{Dãy:[]},visibleLists:{Dãy:[6,6,150,115]},varPositions:{Cửa:[175,6]},guide:'Bấm Vé để chạy một lượt. Xe mở cửa trước, khách cũ xuống đến x=-20, rồi Bạn nhỏ lên đến x=140; sau khi cả hai di chuyển xong xe đóng cửa. Nhật ký ghi đúng thứ tự. Chờ lượt kết thúc rồi bấm lại.',
scripts:[
[0,['flag'],['go',-140,-65]],[3,['flag'],['go',140,-55]],
[2,['click'],['send','Ga']],
[1,['receive','Ga'],['wipe','Dãy'],S('Cửa',1),['send','Mở'],['push','Mở','Dãy'],['send','Xuống'],['push','Xuống','Dãy'],['send','Lên'],['push','Lên','Dãy'],['send','Đóng'],S('Cửa',0),['push','Đóng','Dãy']],
[3,['receive','Xuống'],['go',140,-55],['glide',.65,-20,-55]],
[0,['receive','Lên'],['go',-140,-65],['glide',.65,140,-65]],
[4,['receive','Mở'],['wear','Hai']],[4,['receive','Đóng'],['wear','Một']]
],gestures:[T([H(2),D(.28)],{Cửa:1,list:'Mở',fifthWear:2,x:-140}),T([H(2),D(2.5)],{Cửa:0,list:'Mở,Xuống,Lên,Đóng',x:140,fourthX:-20,fifthWear:1}),T([H(2),D(2.5),H(2),D(2.5)],{Cửa:0,list:'Mở,Xuống,Lên,Đóng',x:140,fourthX:-20})],
bug:s=>bad(s,r=>r[0]==='send'&&r[1]==='Xuống',['together','Xuống']),criteria:['Mở cửa trước khi khách xuống','Đợi khách xuống xong mới cho khách lên','Đóng sau khi khách lên, đúng nhật ký','Cho khách lên khi khách xuống chưa xong','Phát tin Xuống không đợi.'],hint:'Ga đông:Thử thêm khách thứ hai.'
},
{
id:'S100',bg:'lop-hoc',positions:[[-170,-70],[170,-70],[0,-45],[-120,-140],[10,-140],[130,-140]],sizes:[26,26,70,100,100,100],layers:[3,3,5,3,3,3],vars:['Người','Mã','Số thư','Sai','Bận','Nhãn'],hiddenVars:['Bận','Nhãn'],lists:{Dãy:[],Nguồn:[],Chờ:[],A:[],B:[]},visibleLists:{A:[6,6,148,95],B:[326,6,148,95],Chờ:[166,6,150,96]},varPositions:{Người:[165,112],Mã:[165,140],'Số thư':[280,112],Sai:[280,140]},guide:'Bấm bạn bên trái chọn người A (1), bên phải chọn B (2). Gửi tạo thư gốc đánh số; thư chuyển đến hộp của bạn kia, thêm mã vào Chờ. Thẻ Mã chọn số thư. Trả chỉ nhận khi người đang chọn chính là người nhận thư gốc và mã còn Chờ. Hồi âm mang đúng số gốc về hộp người gửi. Bấm cờ xanh xóa. Tối đa sáu thư gốc mỗi lượt.',
scripts:[
[2,['flag'],S('Người',1),S('Mã',1),S('Số thư',0),S('Sai',0),S('Bận',0),['wipe','Dãy'],['wipe','Nguồn'],['wipe','Chờ'],['wipe','A'],['wipe','B'],['go',0,-45]],
[0,['click'],['if',E(V('Bận'),0),[S('Người',1)]]],[1,['click'],['if',E(V('Bận'),0),[S('Người',2)]]],
[3,['click'],['if',and(E(V('Bận'),0),L(V('Số thư'),6)),[S('Bận',1),C('Số thư',1),['push',V('Người'),'Nguồn'],['push',V('Số thư'),'Chờ'],S('Nhãn',J('Gửi #',V('Số thư'))),['send','Chạy thư'],S('Bận',0)]]],
[4,['click'],['if',and(E(V('Bận'),0),G(V('Số thư'),0)),[S('Mã',A(1,mod(V('Mã'),V('Số thư'))))]]],
[5,['click'],['if',E(V('Bận'),0),[S('Bận',1),['either',and(['contains',V('Mã'),'Chờ'],not(E(V('Người'),I(V('Mã'),'Nguồn')))),[['del',['itemnum',V('Mã'),'Chờ'],'Chờ'],S('Nhãn',J('Trả #',V('Mã'))),['send','Chạy thư']],[C('Sai',1),['say','Sai người hoặc đã trả']]],S('Bận',0)]]],
[2,['receive','Chạy thư'],['either',E(V('Người'),1),[['go',-145,-45],['glide',.4,145,-45],S('Nhãn',J('A>B ',V('Nhãn'))),['push',V('Nhãn'),'B']],[['go',145,-45],['glide',.4,-145,-45],S('Nhãn',J('B>A ',V('Nhãn'))),['push',V('Nhãn'),'A']]],['push',V('Nhãn'),'Dãy'],['go',0,-45],['say',V('Nhãn')]]
],gestures:[T([H(3),D(.7),H(1),H(5),D(.7)],{Người:2,'Số thư':1,Mã:1,Sai:0,list:'A>B Gửi #1,B>A Trả #1',say:'B>A Trả #1'}),T([H(3),D(.7),H(5)],{Người:1,'Số thư':1,Sai:1,list:'A>B Gửi #1',say:'Sai người hoặc đã trả'}),T([H(3),D(.7),H(1),H(3),D(.7),H(5),D(.7),H(4),H(0),H(5),D(.7)],{'Số thư':2,Mã:2,Sai:0,list:'A>B Gửi #1,B>A Gửi #2,B>A Trả #1,A>B Trả #2'}),T([H(3),D(.7),H(1),H(5),D(.7),H(5)],{'Số thư':1,Sai:1,list:'A>B Gửi #1,B>A Trả #1',say:'Sai người hoặc đã trả'})],
bug:s=>bad(s,r=>r[0]==='not'&&r[1]?.[0]==='='&&r[1][1]?.[1]==='Người',E(V('Người'),I(V('Mã'),'Nguồn')),'condition'),criteria:['Chọn đúng người gửi, tạo mã thư duy nhất và hộp riêng','Chỉ người nhận gốc hồi âm một lần, giữ mã gốc','Cập nhật Chờ và nhật ký, chặn sai người/trùng','Trả nhầm chính người gửi','Bỏ phủ định khi kiểm người nhận.'],hint:'Hộp thư thứ ba:Thử thêm người C và địa chỉ nhận.',printCompact:true
}
,
{
id:'S140',bg:'dong-co',positions:[[-170,-115],[-140,0],[140,0],[0,-120]],sizes:[35,27,90,100],layers:[3,4,1,3],vars:['Gõ','Khoảng','Nhịp','Tốc độ','Đến','Lệch','Bận','Bắt đầu'],hiddenVars:['Bận','Bắt đầu'],varPositions:{Gõ:[6,6],Khoảng:[135,6],Nhịp:[290,6],'Tốc độ':[6,34],Đến:[160,34],Lệch:[290,34]},guide:'Gõ Chuông lần 1 để bắt đầu đo, gõ lần 2 sau khoảng nghỉ. Khoảng dưới 0,8 giây chọn nhịp nhanh 0,6 giây, từ 0,8 trở lên nhịp chậm 1,2 giây. Thỏ chạy 280 bước đến vạch theo nhịp đã chọn; Lệch là sai số thời gian chạy so với nhịp (làm tròn 0,1 giây). Gõ lại bắt đầu lượt mới. Chỉ có tín hiệu hình.',
scripts:[
[0,['flag'],S('Gõ',0),S('Khoảng',0),S('Nhịp',0),S('Tốc độ',0),S('Đến',0),S('Lệch',0),S('Bận',0)],
[0,['click'],['if',E(V('Bận'),0),[['either',E(V('Gõ'),1),[S('Khoảng',['/',['round',X(10,['timer'])],10]),['either',L(['timer'],.8),[S('Nhịp',.6)],[S('Nhịp',1.2)]],S('Tốc độ',['round',['/',280,V('Nhịp')]]),S('Bận',1),S('Gõ',2),['send','Chạy'],S('Bận',0)],[S('Gõ',1),S('Đến',0),S('Lệch',0),['reset'],['say','Gõ lần nữa!']]]]]],
[1,['flag'],['go',-140,0]],
[1,['receive','Chạy'],['go',-140,0],S('Bắt đầu',['timer']),['glide',V('Nhịp'),140,0],S('Lệch',['/',['round',X(10,abs(M(M(['timer'],V('Bắt đầu')),V('Nhịp'))))],10]),S('Đến',1),['say','Đến vạch']],[3,['receive','Chạy'],['say',J('Nhịp ',V('Nhịp'))]]
],gestures:[T([H(0),D(.12),H(0),D(1.6)],{Gõ:2,Nhịp:.6,'Tốc độ':467,Đến:1,other:140,Bận:0}),T([H(0),D(1.05),H(0),D(1.8)],{Gõ:2,Nhịp:1.2,'Tốc độ':233,Đến:1,other:140,Bận:0}),T([H(0),D(.12),H(0),D(1.5),H(0)],{Gõ:1,Đến:0,Lệch:0})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Nhịp'&&r[2]===.6,S('Nhịp',1.2)),criteria:['Gõ hai lần đo khoảng nghỉ thực','Chọn nhịp và tính tốc độ theo khoảng','Thỏ tới vạch, báo lệch và mở lượt mới','Nhịp nhanh bị đổi thành nhịp chậm','Đặt Nhịp=1,2 ở nhánh nhanh.'],hint:'Vạch xa:Rộng thêm đường và tính lại tốc độ theo độ dài.',printCompact:true
},
{
id:'S141',bg:'lop-hoc',positions:[[-150,-80],[175,-110],[0,18],[-20,-80],[105,-80]],sizes:[36,26,100,100,100],layers:[3,3,3,3,3],vars:['Thu','Nốt','Nhịp','Bận','i','Đã phát'],hiddenVars:['Bận','i'],lists:{Dãy:[],NhịpL:[]},visibleLists:{Dãy:[6,6,145,105]},varPositions:{Thu:[165,6],Nốt:[165,34],Nhịp:[165,62],'Đã phát':[165,90]},guide:'Bấm THU để mở bản ghi mới. Giữ phím hình Nốt (1), thẻ 2 hoặc thẻ NGHỈ (0); mỗi 0,28 giây giữ thêm một nhịp, thả để ghi. Tối đa 6 đoạn. Bấm Bạn nhỏ dừng thu và phát lại tín hiệu trực quan theo đúng số nhịp, kể cả nghỉ; không phát âm.',
scripts:[
[2,['flag'],S('Thu',0),S('Bận',0),S('Nhịp',0),S('Đã phát',0),['wipe','Dãy'],['wipe','NhịpL'],['wear','Một']],
[2,['click'],['if',E(V('Bận'),0),[S('Thu',1),S('Nhịp',0),S('Đã phát',0),['wipe','Dãy'],['wipe','NhịpL'],['wear','Hai']]]],
[0,['click'],['if',E(V('Thu'),1),[S('Nốt',1),['send','Giữ']]]],
[3,['click'],['if',E(V('Thu'),1),[S('Nốt',2),['send','Giữ']]]],
[4,['click'],['if',E(V('Thu'),1),[S('Nốt',0),['send','Giữ']]]],
[2,['receive','Giữ'],['if',and(E(V('Bận'),0),L(['length','Dãy'],6)),[S('Bận',1),S('Nhịp',1),['until',not(['pressed']),[['wait',.28],['if',['pressed'],[C('Nhịp',1)]]]],['push',V('Nhịp'),'NhịpL'],['push',J(J(V('Nốt'),':'),V('Nhịp')),'Dãy'],S('Bận',0)]]],
[1,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Thu',0),S('Đã phát',0),['send','Chiếu'],S('Bận',0)]]],
[2,['receive','Chiếu'],['wear','Một'],S('i',1),['repeat',['length','Dãy'],[S('Nhịp',I(V('i'),'NhịpL')),['say',J('Đang phát ',I(V('i'),'Dãy'))],['wait',X(.28,V('Nhịp'))],C('Đã phát',1),C('i',1)]],['say','Hết bản ghi']]
],gestures:[T([H(2),{hold:{actor:0,x:-150,y:-80,until:{Nhịp:2}}},{waitVar:{Bận:0}},{hold:{actor:4,x:105,y:-80,until:{Nhịp:3}}},{waitVar:{Bận:0}},H(1),D(2.1)],{Thu:0,'Đã phát':2,list:'1:2,0:3',Nhịp:3,say:'Hết bản ghi'}),T([H(2),{hold:{actor:3,x:-20,y:-80,until:{Nhịp:3}}},{waitVar:{Bận:0}},H(1),D(1.4)],{Thu:0,'Đã phát':1,list:'2:3'}),T([H(2),{hold:{actor:0,x:-150,y:-80,until:{Nhịp:2}}},{waitVar:{Bận:0}},H(2),H(1),D(.7)],{Thu:0,'Đã phát':0,list:''})],
bug:s=>bad(s,r=>r[0]==='push'&&Array.isArray(r[1])&&r[1][1]==='Nhịp'&&r[2]==='NhịpL',['push',1,'NhịpL']),criteria:['Mở bản ghi, giữ phím và đếm nhịp','Lưu mã và nhịp, gồm cả nghỉ','Phát trực quan theo từng độ dài ghi, xóa khi thu lại','Phát mỗi đoạn một nhịp','Lưu 1 thay số Nhịp vào NhịpL.'],hint:'Thu dài:Thêm phím 3 và gắn mã màu khác.',printCompact:true
},
{
id:'S142',bg:'bien-dao',positions:[[-145,70],[-110,-125],[110,-125],[-145,0],[-145,-70]],sizes:[26,35,100,26,26],layers:[4,3,3,4,4],vars:['Mã','Số dấu','Đã đi'],lists:{Dãy:[]},visibleLists:{Dãy:[300,6,150,75]},varPositions:{Mã:[6,6],'Số dấu':[135,6],'Đã đi':[6,34]},guide:'Chuông là dấu 1, phao là dấu 2. Gõ hai dấu tạo mã 11, 12, 21 hoặc 22. Ba tàu xếp từ trên xuống có mã lần lượt 11,12,21; chỉ tàu đúng mã chưa đi mới rời bến. Mã 22 không khớp. Nhật ký ghi thứ tự tàu xuất cảng; gõ tiếp tạo mã mới. Không dùng âm.',
scripts:[
[1,['flag'],S('Mã',0),S('Số dấu',0),S('Đã đi',0),['wipe','Dãy'],['say','Dấu 1']],
[0,['flag'],['go',-145,70],['say','11']],[3,['flag'],['go',-145,0],['say','12']],[4,['flag'],['go',-145,-70],['say','21']],
[1,['click'],['if',E(V('Số dấu'),2),[S('Số dấu',0),S('Mã',0)]],S('Mã',A(X(10,V('Mã')),1)),C('Số dấu',1),['if',E(V('Số dấu'),2),[['send','Rời bến']]]],
[2,['click'],['if',E(V('Số dấu'),2),[S('Số dấu',0),S('Mã',0)]],S('Mã',A(X(10,V('Mã')),2)),C('Số dấu',1),['if',E(V('Số dấu'),2),[['send','Rời bến']]]],
[0,['receive','Rời bến'],['if',and(E(V('Mã'),11),L(['pos'],0)),[['go',155,70],['push',11,'Dãy'],C('Đã đi',1)]]],
[3,['receive','Rời bến'],['if',and(E(V('Mã'),12),L(['pos'],0)),[['go',155,0],['push',12,'Dãy'],C('Đã đi',1)]]],
[4,['receive','Rời bến'],['if',and(E(V('Mã'),21),L(['pos'],0)),[['go',155,-70],['push',21,'Dãy'],C('Đã đi',1)]]]
],gestures:[T([H(1),H(2),D(.3),H(2),H(1),D(.3),H(1),H(1)],{'Đã đi':3,Mã:11,list:'12,21,11',x:155,fourthX:155,fifthX:155}),T([H(2),H(2)],{'Đã đi':0,Mã:22,list:'',x:-145,fourthX:-145,fifthX:-145}),T([H(1),H(1),D(.3),H(1),H(1)],{'Đã đi':1,Mã:11,list:'11',x:155,fourthX:-145})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Mã'&&r[2]===12,E(V('Mã'),21),'condition'),criteria:['Gõ hai dấu tạo đúng mã','Chỉ tàu mang mã khớp và chưa rời hàng được đi','Nhật ký đúng thứ tự, không lặp','Tàu 12 nghe mã 21','Thay điều kiện Mã=12 thành 21.'],hint:'Tàu thứ tư:Thêm tàu mã 22, kiểm đi mỗi tàu một lần.',printCompact:true
},
{
id:'S149',bg:'lop-hoc',positions:[[-95,-40],[175,-125],[-165,-125],[0,-4],[95,32]],sizes:[33,27,28,33,33],layers:[4,3,3,4,4],vars:['Gốc','Bước','Dịch','N1','N2','N3','Khoảng 1','Khoảng 2','Đều','i'],hiddenVars:['i','N1','N2','N3','Đều'],lists:{Dãy:[],GốcL:[]},visibleLists:{Dãy:[6,6,108,100],GốcL:[6,112,108,100]},varPositions:{Gốc:[153,6],Bước:[265,6],Dịch:[370,6],'Khoảng 1':[145,34],'Khoảng 2':[265,34]},guide:'Bấm Nốt trái để chọn gốc 1/2/3. Bấm Thẻ số đổi khoảng cách 2/3 giữa các nốt. Ba nốt được dựng bằng các số Gốc, Gốc+Bước, Gốc+2×Bước; bấm Bạn nhỏ chuyển cả nhóm lên 2 đơn vị hoặc về gốc. Hai danh sách gốc và đã dịch giúp đối chiếu khoảng cách. Đây là biểu diễn số bằng vị trí, không phát nhạc.',
scripts:[
[0,['flag'],S('Gốc',1),S('Bước',2),S('Dịch',0),['send','Vẽ']],
[0,['click'],S('Gốc',A(1,mod(V('Gốc'),3))),['send','Vẽ']],
[2,['click'],S('Bước',M(5,V('Bước'))),['send','Vẽ']],
[1,['click'],S('Dịch',M(2,V('Dịch'))),['send','Vẽ']],
[0,['receive','Vẽ'],['wipe','GốcL'],['wipe','Dãy'],S('i',0),['repeat',3,[['push',A(V('Gốc'),X(V('i'),V('Bước'))),'GốcL'],['push',A(A(V('Gốc'),X(V('i'),V('Bước'))),V('Dịch')),'Dãy'],C('i',1)]],S('N1',I(1,'Dãy')),S('N2',I(2,'Dãy')),S('N3',I(3,'Dãy')),S('Khoảng 1',M(V('N2'),V('N1'))),S('Khoảng 2',M(V('N3'),V('N2'))),['either',E(V('Khoảng 1'),V('Khoảng 2')),[S('Đều','Có')],[S('Đều','Không')]],['go',-95,A(-58,X(18,V('N1')))],['say',V('N1')],['send','Hiện']],
[3,['receive','Hiện'],['go',0,A(-58,X(18,V('N2')))],['say',V('N2')]],
[4,['receive','Hiện'],['go',95,A(-58,X(18,V('N3')))],['say',V('N3')]]
],gestures:[T([H(2),H(1)],{Gốc:1,Bước:3,Dịch:2,N1:3,N2:6,N3:9,'Khoảng 1':3,'Khoảng 2':3,Đều:'Có',list:'3,6,9',y:-4,fourthY:50,fifthY:104}),T([H(0),H(0),H(1)],{Gốc:3,Bước:2,Dịch:2,N1:5,N2:7,N3:9,list:'5,7,9',y:32,fourthY:68,fifthY:104}),T([H(2),H(1),H(1)],{Gốc:1,Bước:3,Dịch:0,N1:1,N2:4,N3:7,list:'1,4,7',y:-40,fourthY:14,fifthY:68})],
bug:s=>bad(s,r=>r[0]==='push'&&r[2]==='Dãy',['push',A(V('Gốc'),X(V('i'),V('Bước'))),'Dãy']),criteria:['Chọn gốc và khoảng cách độc lập','Tạo 3 giá trị và danh sách gốc','Dịch cả 3 cùng lượng, vị trí và khoảng cách đúng','Dịch không có tác dụng','Quên cộng biến Dịch vào danh sách Dãy.'],hint:'Dịch xuống:Thêm trạng thái Dịch=-2 và kiểm khoảng cách.',printCompact:true
},
{
id:'S150',bg:'bien-dao',positions:[[-145,-70],[0,-135],[140,-135],[-140,-135],[-25,-30]],sizes:[28,33,100,100,65],layers:[4,3,3,3,1],pen:true,vars:['Chặng','Dấu','Nhịp mẫu','Hướng','Độ dài','Sai đầu','Đã đi','Bận'],hiddenVars:['Bận'],lists:{Dãy:[],HD:[1,2,1],DD:[2,1,1]},visibleLists:{Dãy:[325,6,150,112]},varPositions:{Chặng:[6,6],Dấu:[130,6],'Nhịp mẫu':[6,90],Hướng:[6,34],'Độ dài':[130,34],'Sai đầu':[6,62],'Đã đi':[130,62]},guide:'Chuông hiển thị hai số Dấu (1 phải, 2 lên) và Nhịp mẫu (1 hoặc 2). Chọn Hướng bằng thẻ trái, Độ dài bằng thẻ phải; bấm Thuyền để giải mã. Đúng thì đi 40 bước mỗi đơn vị và chuyển chặng, sai giữ vị trí và ghi chặng sai đầu tiên. Có 3 chặng, cờ xanh làm lại. Chỉ dùng tín hiệu nhìn.',
scripts:[
[0,['flag'],['clear'],['up'],['go',-145,-70],S('Chặng',1),S('Hướng',1),S('Độ dài',1),S('Sai đầu',0),S('Đã đi',0),S('Bận',0),['wipe','Dãy'],['send','Tín hiệu']],
[1,['receive','Tín hiệu'],['either',L(V('Chặng'),4),[S('Dấu',I(V('Chặng'),'HD')),S('Nhịp mẫu',I(V('Chặng'),'DD')),['say',J(J(V('Dấu'),':'),V('Nhịp mẫu'))]],[S('Dấu',0),S('Nhịp mẫu',0),['say','Đến nơi']]]],
[3,['click'],['if',E(V('Bận'),0),[S('Hướng',M(3,V('Hướng')))]]],
[2,['click'],['if',E(V('Bận'),0),[S('Độ dài',M(3,V('Độ dài')))]]],
[0,['click'],['if',and(E(V('Bận'),0),L(V('Chặng'),4)),[S('Bận',1),['either',and(E(V('Hướng'),V('Dấu')),E(V('Độ dài'),V('Nhịp mẫu'))),[['say',''],['penColor','#F3C460'],['width',4],['down'],['either',E(V('Hướng'),1),[['glide',.3,A(['pos'],X(40,V('Độ dài'))),['height']]],[['glide',.3,['pos'],A(['height'],X(40,V('Độ dài')))]]],['up'],['push',J(J(V('Hướng'),':'),V('Độ dài')),'Dãy'],C('Đã đi',X(40,V('Độ dài'))),C('Chặng',1),['send','Tín hiệu']],[['if',E(V('Sai đầu'),0),[S('Sai đầu',V('Chặng'))]],['say','Chưa đúng mã']]],S('Bận',0)]]]
],gestures:[T([H(0),H(2),H(0),D(.7),H(3),H(2),H(0),D(.7),H(3),H(0),D(.7)],{Chặng:4,'Sai đầu':1,'Đã đi':160,list:'1:2,2:1,1:1',x:-25,y:-30,penLength:160}),T([H(2),H(0),D(.7),H(0)],{Chặng:2,'Sai đầu':2,'Đã đi':80,list:'1:2',x:-65,y:-70}),T([H(3),H(0),H(0)],{Chặng:1,'Sai đầu':1,'Đã đi':0,list:'',x:-145,y:-70})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Sai đầu'&&Array.isArray(r[2]),S('Sai đầu',0)),criteria:['Hiện tín hiệu hướng và độ dài từng chặng','So cả hai số, đi đúng véc-tơ và vẽ dấu đường','Ghi chặng hiểu nhầm đầu, đủ 3 chặng mới đến','Mất chặng sai đầu tiên','Gán Sai đầu=0 khi sai.'],hint:'Hải trình mới:Thêm hướng trái và một chặng đi về.',printCompact:true
},
{
id:'S172',bg:'duong-pho',positions:[[-120,0],[175,-125],[120,0]],sizes:[11,26,65],layers:[4,3,1],pen:true,vars:['Nét'],guide:'Bấm Xe đổi cỡ nét 20 hoặc 40. Bấm vạch đích để Bút kẻ đường dài 240, xen kẽ đoạn vẽ và đoạn hở cùng độ dài. Khi đổi cỡ vẽ lại nét cũ bị xóa.',
scripts:[
[1,['flag'],S('Nét',20)],[1,['click'],S('Nét',M(60,V('Nét')))],
[2,['click'],['send','Kẻ']],
[0,['flag'],['clear'],['up'],['go',-120,0]],
[0,['receive','Kẻ'],['clear'],['up'],['go',-120,0],['penColor','#f8cc65'],['width',5],['repeat',['/',120,V('Nét')],[['down'],['dx',V('Nét')],['up'],['dx',V('Nét')]]]]
],gestures:[T([H(2)],{Nét:20,lines:6,penLength:120,x:120}),T([H(1),H(2)],{Nét:40,lines:3,penLength:120,x:120}),T([H(2),H(1),H(2),H(1),H(2)],{Nét:20,lines:6,penLength:120,x:120})],
bug:s=>bad(s,r=>r[0]==='repeat'&&Array.isArray(r[1]),['repeat',['/',120,V('Nét')],[['down'],['dx',V('Nét')],['down'],['dx',V('Nét')]]]),criteria:['Chọn cỡ nét đứt','Xen kẽ hai đoạn bằng nhau qua vòng lặp','Tổng dài 240; khoảng hở đều, xóa khi đổi','Mất khoảng hở','Đổi nhấc bút thành đặt bút.'],hint:'Đường dài:Kẻ 360 bước với nét 30 và khoảng hở 30.'
},
{
id:'S173',bg:'duoi-bien',positions:[[-160,0],[175,-125],[0,40]],sizes:[10,26,75],layers:[4,3,3],pen:true,vars:['Cao','Góc'],hiddenVars:['Góc'],guide:'Kéo Phao lên xuống, lấy độ cao y (lấy trị tuyệt đối nếu dưới mặt nước) làm biên độ. Bấm Cá để vẽ hai sóng: góc từ 0 đến 720°, mỗi 45° tiến 20 bước; y bằng Cao×sin(góc), đầu và cuối ngang mặt nước. Mỗi lần bấm Cá xóa nét trước rồi vẽ lại. Cờ xanh đưa Phao về cao 40.',
scripts:[
[2,['flag'],S('Cao',40),['go',0,40]],
[2,['click'],['until',not(['pressed']),[['sety',['my']]]],S('Cao',abs(['height']))],
[1,['click'],['send','Sóng']],
[0,['receive','Sóng'],['clear'],['up'],['go',-160,0],S('Góc',0),['down'],['repeat',16,[C('Góc',45),['go',A(['pos'],20),X(V('Cao'),['math','sin',V('Góc')])]]],['up']]
],gestures:[T([drag(2,[0,40],[0,60]),H(1),D(.9)],{Cao:60,lines:16,minY:-60,maxY:60,x:160,y:0}),T([H(1),D(.9)],{Cao:40,lines:16,minY:-40,maxY:40,x:160,y:0}),T([drag(2,[0,40],[0,10]),H(1),D(.9)],{Cao:10,lines:16,minY:-10,maxY:10,x:160,y:0})],
bug:s=>bad(s,r=>r[0]==='go'&&Array.isArray(r[2])&&r[2][0]==='×',['go',A(['pos'],20),abs(X(V('Cao'),['math','sin',V('Góc')]))]),criteria:['Kéo phao chọn biên độ hợp lệ','Tính y luân phiên dương và âm','Hai sóng về cùng mực, đỉnh đúng độ cao','Chỉ có sóng phía trên','Lấy trị tuyệt đối của y.'],hint:'Một sóng:Thử lặp 8 đoạn với cùng quy tắc.'
},
{
id:'S182',bg:'san-truong',positions:[[-60,-60],[178,-125],[150,80]],sizes:[11,27,60],layers:[4,3,1],pen:true,vars:['Cỡ'],guide:'Bấm Bạn nhỏ chọn cỡ 60/90/120. Bấm Trường học để Bút gọi khối riêng Tường, vẽ hình vuông cạnh Cỡ từ (-Cỡ/2,-60). Chân mái là hai góc trên tường; đỉnh mái cao hơn Cỡ/2. Thay cỡ nhà vẫn liền mái.',
scripts:[
[1,['flag'],S('Cỡ',60)],[1,['click'],S('Cỡ',A(60,mod(M(V('Cỡ'),30),90)))],
[2,['click'],['send','Nhà']],
[0,['flag'],['clear'],['up']],
[0,['receive','Nhà'],['clear'],['up'],['go',X(-.5,V('Cỡ')),-60],['width',4],['penColor','#926f49'],['down'],['dir',0],['call','Tường'],['up'],['go',X(-.5,V('Cỡ')),A(-60,V('Cỡ'))],['penColor','#bc6953'],['down'],['go',0,A(-60,X(1.5,V('Cỡ')))],['go',X(.5,V('Cỡ')),A(-60,V('Cỡ'))],['up']],
[0,['define','Tường'],['repeat',4,[['move',V('Cỡ')],['turn',90]]]]
],gestures:[T([H(2)],{Cỡ:60,lines:6,penLength:324.8528137424,x:30,y:0}),T([H(1),H(2)],{Cỡ:90,lines:6,penLength:487.2792206136,x:45,y:30}),T([H(1),H(1),H(2)],{Cỡ:120,lines:6,penLength:649.7056274848,x:60,y:60})],
bug:s=>bad(s,r=>r[0]==='go'&&Array.isArray(r[1])&&r[1][0]==='×'&&r[1][1]===.5,['go',60,A(-60,V('Cỡ'))]),criteria:['Chọn cỡ nhà','Khối riêng Tường lặp bốn cạnh','Hai chân mái đúng góc trên, nhà liền nét','Chân mái phải sai vị trí','Đặt x chân mái phải luôn 60.'],hint:'Nhà rộng:Thử khối Tường nhận chiều rộng và cao riêng.'
}
,
{
id:'S199',bg:'lop-hoc',positions:[[0,0],[175,-125],[-155,-125],[0,0],[-5,-125],[175,100]],sizes:[9,26,65,100,100,100],layers:[5,3,3,1,3,3],pen:true,vars:['Phần','Điểm','i','j','Góc','X','Y','Bận'],hiddenVars:['i','j','Góc','X','Y','Bận'],lists:{Dãy:[],XX:[],YY:[]},visibleLists:{Dãy:[6,6,140,98]},varPositions:{Phần:[155,6],Điểm:[155,34]},guide:'Bấm Mốc vàng chọn 2/3/4 phần. Bấm 2 hoặc 3 điểm bất kỳ trong bảng vẽ, tránh tâm; lưu tọa độ từng điểm. Bấm Bạn đồng hành để quay nét gốc quanh tâm theo mỗi góc 360/Phần, dùng cùng danh sách điểm, vẽ các bản sao khác góc. Nút Xóa bỏ nét cũ và điểm. Đổi Phần rồi vẽ lại không mất điểm.',
scripts:[
[0,['flag'],S('Phần',2),S('Bận',0),S('Điểm',0),['clear'],['up'],['wipe','Dãy'],['wipe','XX'],['wipe','YY']],
[2,['click'],['if',E(V('Bận'),0),[S('Phần',A(2,mod(M(V('Phần'),1),3)))]]],
[3,['click'],['if',and(E(V('Bận'),0),L(V('Điểm'),3)),[S('X',['round',['mx']]),S('Y',['round',['my']]),['push',V('X'),'XX'],['push',V('Y'),'YY'],['push',J(J(V('X'),':'),V('Y')),'Dãy'],C('Điểm',1),['together','Vẽ gốc']]]],
[0,['receive','Vẽ gốc'],['clear'],['up'],['penColor','#397f9a'],['width',3],['go',I(1,'XX'),I(1,'YY')],['down'],S('i',2),['repeat',M(V('Điểm'),1),[['go',I(V('i'),'XX'),I(V('i'),'YY')],C('i',1)]],['up']],
[1,['click'],['if',and(E(V('Bận'),0),G(V('Điểm'),1)),[S('Bận',1),['send','Quay'],S('Bận',0)]]],
[0,['receive','Quay'],['clear'],['width',3],['penColor','#dd9364'],S('j',0),['repeat',V('Phần'),[S('Góc',['/',X(360,V('j')),V('Phần')]),['up'],S('i',1),['repeat',V('Điểm'),[S('X',I(V('i'),'XX')),S('Y',I(V('i'),'YY')),['go',M(X(V('X'),['math','cos',V('Góc')]),X(V('Y'),['math','sin',V('Góc')])),A(X(V('X'),['math','sin',V('Góc')]),X(V('Y'),['math','cos',V('Góc')]))],['down'],C('i',1)]],['up'],C('j',1)]]],
[4,['click'],['if',E(V('Bận'),0),[['send','Xóa']]]],
[0,['receive','Xóa'],['clear'],['up'],['wipe','Dãy'],['wipe','XX'],['wipe','YY'],S('Điểm',0)]
],gestures:[T([P(40,20,'Bảng nét'),P(80,20,'Bảng nét'),H(1),D(.5)],{Phần:2,Điểm:2,list:'40:20,80:20',lines:2,penLength:80,x:-80,y:-20}),T([H(2),P(30,0,'Bảng nét'),P(60,0,'Bảng nét'),P(60,30,'Bảng nét'),H(1),D(.5)],{Phần:3,Điểm:3,list:'30:0,60:0,60:30',lines:6,penLength:180}),T([H(2),H(2),P(20,10,'Bảng nét'),P(50,10,'Bảng nét'),H(1),D(.5)],{Phần:4,Điểm:2,lines:4,penLength:120}),T([P(40,20,'Bảng nét'),P(80,20,'Bảng nét'),H(1),D(.3),H(4)],{Điểm:0,list:'',lines:0})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Góc'&&Array.isArray(r[2]),S('Góc',0)),criteria:['Chọn số phần, lưu 2–3 điểm thật','Quay từng điểm bằng góc chia đều quanh tâm','Các nét giữ chiều dài, đủ phần và xóa được','Mọi bản sao chồng lên nhau','Đặt Góc=0 thay vì 360×j/Phần.'],hint:'Nét dài:Cho phép 5 điểm và kiểm tổng độ dài.',printCompact:true
},
{
id:'S200',bg:'lop-hoc',positions:[[-120,65],[178,-125],[-165,-125],[0,0],[0,-125]],sizes:[9,27,28,100,100],layers:[5,3,3,1,3],pen:true,vars:['Màu','Ô','Nhóm','i','Hàng','Cột','Bận','Trước'],hiddenVars:['i','Hàng','Cột','Bận','Trước'],lists:{Dãy:[0,0,0,0,0,0],ÔL:[],Cũ:[]},visibleLists:{Dãy:[6,6,115,120]},varPositions:{Màu:[135,6],Ô:[245,6],Nhóm:[135,34]},guide:'Chọn Thẻ số đổi màu 1 (xanh), 2 (cam), 0 (tẩy). Bấm ô lưới 2 hàng ×3 cột để tô; mỗi lần thực sự đổi màu lưu mã ô và màu cũ. Nhóm đếm các dải màu liền nhau theo từng hàng, không nối qua mép hàng. Nút Hoàn tác trả lại màu trước của đúng ô sau cùng. Bấm Rô-bốt dựng lại bản vẽ từ Dãy màu đã lưu.',
scripts:[
[0,['flag'],['clear'],['up'],S('Màu',1),S('Ô',0),S('Nhóm',0),S('Bận',0),['wipe','ÔL'],['wipe','Cũ'],S('i',1),['repeat',6,[['replace',V('i'),0,'Dãy'],C('i',1)]]],
[2,['click'],['if',E(V('Bận'),0),[S('Màu',mod(A(V('Màu'),1),3))]]],
[3,['click'],['if',E(V('Bận'),0),[S('Cột',A(1,['math','floor',['/',A(['mx'],105),70]])),S('Hàng',A(1,['math','floor',['/',M(70,['my']),70]])),S('Ô',A(X(3,M(V('Hàng'),1)),V('Cột'))),['if',and(G(V('Ô'),0),L(V('Ô'),7)),[['if',not(E(I(V('Ô'),'Dãy'),V('Màu'))),[['push',V('Ô'),'ÔL'],['push',I(V('Ô'),'Dãy'),'Cũ'],['replace',V('Ô'),V('Màu'),'Dãy'],['send','Dựng']]]]]]]],
[4,['click'],['if',and(E(V('Bận'),0),G(['length','ÔL'],0)),[S('Ô',I(['length','ÔL'],'ÔL')),['replace',V('Ô'),I(['length','Cũ'],'Cũ'),'Dãy'],['del','last','ÔL'],['del','last','Cũ'],['send','Dựng']]]],
[1,['click'],['if',E(V('Bận'),0),[['send','Dựng']]]],
[0,['receive','Dựng'],S('Bận',1),['clear'],['width',48],['up'],S('i',1),S('Nhóm',0),S('Trước',0),['repeat',6,[S('Hàng',['math','floor',['/',M(V('i'),1),3]]),S('Cột',mod(M(V('i'),1),3)),['if',E(V('Cột'),0),[S('Trước',0)]],['if',G(I(V('i'),'Dãy'),0),[['if',not(E(I(V('i'),'Dãy'),V('Trước'))),[C('Nhóm',1)]],['either',E(I(V('i'),'Dãy'),1),[['penColor','#408ead']],[['penColor','#e3a15a']]],['go',A(-76,X(70,V('Cột'))),M(35,X(70,V('Hàng')))],['down'],['dx',12],['up']]],S('Trước',I(V('i'),'Dãy')),C('i',1)]],['go',-120,65],S('Bận',0)]
],gestures:[T([P(-70,35,'Lưới điểm ảnh'),P(0,35,'Lưới điểm ảnh'),P(-70,-35,'Lưới điểm ảnh'),H(2),P(70,35,'Lưới điểm ảnh'),H(1)],{Màu:2,list:'1,1,2,1,0,0',Nhóm:3,lines:4,penLength:48}),T([P(-70,35,'Lưới điểm ảnh'),H(2),P(-70,35,'Lưới điểm ảnh'),H(4)],{Màu:2,list:'1,0,0,0,0,0',Nhóm:1,lines:1}),T([P(-70,35,'Lưới điểm ảnh'),P(70,35,'Lưới điểm ảnh'),P(-70,35,'Lưới điểm ảnh'),H(4)],{Màu:1,list:'1,0,0,0,0,0',Nhóm:1,lines:1}),T([P(-70,35,'Lưới điểm ảnh'),H(2),H(2),P(-70,35,'Lưới điểm ảnh'),H(1)],{Màu:0,list:'0,0,0,0,0,0',Nhóm:0,lines:0})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Trước'&&Array.isArray(r[2]),S('Trước',0)),criteria:['Chọn màu và ô, lưu mã màu','Gom dải cùng màu liền nhau từng hàng','Hoàn tác đúng màu cũ, phục dựng từ danh sách','Tính từng ô thành một nhóm','Đặt Trước=0 ở mỗi ô thay vì màu vừa xét.'],hint:'Ảnh nhiều hàng:Thử lưới 3×3 và quy tắc nhóm theo hàng.',printCompact:true
}
,{
id:'S217',bg:'lop-hoc',positions:[[-150,-88],[150,-88],[0,5]],sizes:[28,28,100],layers:[3,3,4],vars:['Trang'],guide:'Bấm Sách để lật từ trang 0 sang 1, 2, 3… Cú xét phần dư khi chia 2; nền trang xanh có dấu ✓ nếu chẵn, nền trắng nếu lẻ. Cờ xanh mở lại trang 0.',
scripts:[[2,['flag'],S('Trang',0),['wear','Hai']],[2,['click'],C('Trang',1),['either',E(mod(V('Trang'),2),0),[['wear','Hai']],[['wear','Một']]]]],
gestures:[T([H(2),H(2)],{Trang:2,thirdWear:2}),T([H(2)],{Trang:1,thirdWear:1}),T([H(2),H(2),H(2),H(2)],{Trang:4,thirdWear:2})],
bug:s=>bad(s,r=>r[0]==='mod',['mod',V('Trang'),3],'condition'),criteria:['Lật đúng số trang','Chia 2 lấy phần dư','Đánh dấu chẵn trên sách','Trang 2 không có dấu','Chia lấy dư cho 3 thay vì 2.'],hint:'Trang lẻ:Đổi dấu ✓ thành nhãn LẺ.'
}
,{
id:'S223',bg:'duong-pho',positions:[[-140,-70],[145,-70],[0,10]],sizes:[27,30,100],layers:[3,3,4],vars:['Tuổi','Giá','Giảm'],guide:'Bấm Bạn nhỏ để đổi tuổi 10, 11, 12, 13 rồi về 10. Bấm Vé A để in giá: vé thường 40 nghìn, trẻ dưới 12 được giảm 15 nghìn. Ô Giá và Giảm là số nghìn đồng; đổi tuổi rồi in vé mới.',
scripts:[[0,['flag'],S('Tuổi',10),S('Giá',0),S('Giảm',0)],[0,['click'],S('Tuổi',A(10,mod(M(V('Tuổi'),9),4)))],[2,['click'],['either',L(V('Tuổi'),12),[S('Giảm',15)],[S('Giảm',0)]],S('Giá',M(40,V('Giảm'))),['say',J('Trả ',J(V('Giá'),' nghìn'))]]],
gestures:[T([H(2)],{Tuổi:10,Giá:25,Giảm:15,say:'Trả 25 nghìn'}),T([H(0),H(0),H(2)],{Tuổi:12,Giá:40,Giảm:0}),T([H(0),H(2)],{Tuổi:11,Giá:25,Giảm:15}),T([H(0),H(0),H(0),H(2)],{Tuổi:13,Giá:40,Giảm:0})],
bug:s=>bad(s,r=>r[0]==='<'&&r[1]?.[1]==='Tuổi',L(V('Tuổi'),10),'condition'),criteria:['Chọn tuổi thực','So tuổi với ngưỡng 12','In giá và giảm đúng','Tuổi 10 bị tính vé thường','So với 10 thay 12.'],hint:'Đổi giá:Thử giá 50, giảm 20 nghìn.'
}
,{
id:'S230',bg:'khu-vuon',positions:[[-165,-125],[165,-125],[0,-80]],sizes:[22,22,65],layers:[3,3,4],pen:true,vars:['Luống','Cây','Tổng','i'],hiddenVars:['i'],lists:{Dãy:[]},visibleLists:{Dãy:[6,6,100,100]},varPositions:{Luống:[115,6],Cây:[245,6],Tổng:[365,6]},guide:'Bấm Mầm cây chọn 1–4 luống; bấm Ong để trồng. Luống đầu 2 cây, mỗi luống sau thêm 2. Hoa vẽ mỗi luống thành hàng dấu xanh: một dấu là một cây. Dãy lưu số cây từng luống; Cây là luống đông nhất, Tổng là tất cả.',
scripts:[[0,['flag'],S('Luống',1),S('Tổng',0),S('Cây',0),['clear'],['wipe','Dãy']],[0,['click'],S('Luống',A(1,mod(V('Luống'),4)))],[1,['click'],['send','Trồng']],[2,['receive','Trồng'],['clear'],['up'],S('Cây',0),S('Tổng',0),['wipe','Dãy'],S('i',0),['penColor','#3d9c69'],['width',12],['repeat',V('Luống'),[C('Cây',2),C('Tổng',V('Cây')),['push',V('Cây'),'Dãy'],['go',-110,M(75,X(42,V('i')))],['repeat',V('Cây'),[['down'],['dx',3],['up'],['dx',20]]],C('i',1)]],['go',0,-110]]],
gestures:[T([H(0),H(0),H(0),H(1),D(1.5)],{Luống:4,Cây:8,Tổng:20,list:'2,4,6,8',lines:20,penLength:60}),T([H(1),D(1.5)],{Luống:1,Cây:2,Tổng:2,list:'2',lines:2}),T([H(0),H(0),H(1),D(1.5)],{Luống:3,Cây:6,Tổng:12,list:'2,4,6',lines:12})],
bug:s=>bad(s,r=>r[0]==='add'&&r[1]==='Cây',C('Cây',1)),criteria:['Chọn số luống','Tăng hai cây mỗi luống, vẽ đúng số dấu','Tổng và luống đông nhất khớp Dãy','Chỉ tăng một cây','Đổi thêm 2 thành thêm 1.'],hint:'Luống dài:Thử luống đầu 3 cây.',printCompact:true
}
,{
id:'S231',bg:'duong-pho',positions:[[-155,-90],[150,-90],[0,10]],sizes:[27,30,100],layers:[3,3,4],vars:['Lớn','Trẻ','Vé lẻ','Vé nhóm','Tiết kiệm','Chọn'],varPositions:{Lớn:[6,6],Trẻ:[130,6],'Vé lẻ':[6,34],'Vé nhóm':[130,34],'Tiết kiệm':[6,62],Chọn:[130,62]},guide:'Bấm Bạn nhỏ chọn 1–3 người lớn, Xe chọn 0–3 trẻ. Vé lẻ: lớn 40, trẻ 25 (nghìn). Một gói gia đình gồm 2 lớn và 2 trẻ giá 100, người dư mua vé lẻ. Chỉ đủ cả hai mới dùng gói. Bấm Vé để tính phương án, số tiền tiết kiệm.',
scripts:[[0,['flag'],S('Lớn',1),S('Trẻ',0),S('Vé lẻ',0),S('Vé nhóm',0),S('Tiết kiệm',0),S('Chọn','Chờ')],[0,['click'],S('Lớn',A(1,mod(V('Lớn'),3)))],[1,['click'],S('Trẻ',mod(A(V('Trẻ'),1),4))],[2,['click'],S('Vé lẻ',A(X(V('Lớn'),40),X(V('Trẻ'),25))),S('Vé nhóm',V('Vé lẻ')),['if',and(G(V('Lớn'),1),G(V('Trẻ'),1)),[S('Vé nhóm',A(100,A(X(M(V('Lớn'),2),40),X(M(V('Trẻ'),2),25))))]],S('Tiết kiệm',M(V('Vé lẻ'),V('Vé nhóm'))),['either',G(V('Tiết kiệm'),0),[S('Chọn','Nhóm')],[S('Chọn','Lẻ')]],['say',J(V('Chọn'),J(' · ',V('Tiết kiệm')))]]],
gestures:[T([H(0),H(1),H(1),H(2)],{Lớn:2,Trẻ:2,'Vé lẻ':130,'Vé nhóm':100,'Tiết kiệm':30,Chọn:'Nhóm'}),T([H(0),H(0),H(1),H(1),H(1),H(2)],{Lớn:3,Trẻ:3,'Vé lẻ':195,'Vé nhóm':165,'Tiết kiệm':30,Chọn:'Nhóm'}),T([H(1),H(1),H(1),H(2)],{Lớn:1,Trẻ:3,'Vé lẻ':115,'Vé nhóm':115,'Tiết kiệm':0,Chọn:'Lẻ'}),T([H(0),H(0),H(1),H(2)],{Lớn:3,Trẻ:1,'Vé lẻ':145,'Vé nhóm':145,'Tiết kiệm':0,Chọn:'Lẻ'})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Vé nhóm'&&r[2]?.[0]==='+',S('Vé nhóm',V('Vé lẻ'))),criteria:['Chọn hai số độc lập','Tính vé lẻ và gói hợp lệ kể cả người dư','Chọn ít tiền hơn, hiện khoản tiết kiệm','Không áp dụng giá gói','Gán Vé nhóm bằng Vé lẻ dù đủ điều kiện.'],hint:'Gói mới:Thử giá gói 110 và so kết quả.',printCompact:true
}
,{
id:'S232',bg:'ao-sen',positions:[[-165,-120],[165,-120],[0,0],[-145,55]],sizes:[24,24,100,100],layers:[3,3,2,4],pen:true,vars:['Mở vòi 2','Sau mở','Phút đầy','Vòi 1','Vòi 2'],varPositions:{'Mở vòi 2':[6,6],'Sau mở':[6,34],'Phút đầy':[6,62],'Vòi 1':[330,6],'Vòi 2':[330,34]},guide:'Bình chứa 20 lít. Vòi 1 chảy 3 lít/phút từ đầu; vòi 2 chảy 2 lít/phút sau 0, 2 hoặc 4 phút (bấm Giọt). Bấm Cá tính lúc đầy, phần của từng vòi. Bình hiển thị hai đoạn nước nối tiếp: xanh đậm lượng vòi 1, xanh nhạt lượng vòi 2; tổng đúng 20 lít.',
scripts:[[3,['flag'],S('Mở vòi 2',0)],[3,['click'],S('Mở vòi 2',mod(A(V('Mở vòi 2'),2),6))],[1,['click'],['send','Đầy']],[2,['flag'],['clear'],['up'],S('Sau mở',0),S('Phút đầy',0),S('Vòi 1',0),S('Vòi 2',0)],[2,['receive','Đầy'],S('Sau mở',['/',M(20,X(3,V('Mở vòi 2'))),5]),S('Phút đầy',A(V('Mở vòi 2'),V('Sau mở'))),S('Vòi 1',X(3,V('Phút đầy'))),S('Vòi 2',X(2,V('Sau mở'))),['clear'],['up'],['go',0,-75],['width',22],['penColor','#40859e'],['down'],['dy',X(6,V('Vòi 1'))],['penColor','#8bd7e9'],['dy',X(6,V('Vòi 2'))],['up'],['go',0,0]]],
gestures:[T([H(3),H(1)],{'Mở vòi 2':2,'Sau mở':2.8,'Phút đầy':4.8,'Vòi 1':14.4,'Vòi 2':5.6,lines:2,penLength:120}),T([H(1)],{'Mở vòi 2':0,'Sau mở':4,'Phút đầy':4,'Vòi 1':12,'Vòi 2':8,lines:2,penLength:120}),T([H(3),H(3),H(1)],{'Mở vòi 2':4,'Sau mở':1.6,'Phút đầy':5.6,'Vòi 1':16.8,'Vòi 2':3.2,penLength:120})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Vòi 2'&&Array.isArray(r[2]),S('Vòi 2',X(2,V('Phút đầy')))),criteria:['Chọn thời điểm mở vòi 2','Tính lượng còn và thời gian hai vòi cùng chảy','Hiện phần riêng và đầy đúng 20 lít','Vòi 2 tính cả thời gian chưa mở','Nhân 2 với Phút đầy thay vì Sau mở.'],hint:'Bình khác:Thử 30 lít với cùng lưu lượng.',printCompact:true
}
,{
id:'S266',bg:'lop-hoc',positions:[[-150,-30],[150,-30],[-150,55]],sizes:[26,26,75],layers:[3,3,4],vars:['Tên'],guide:'Thư chỉ gửi cho An (Bạn đồng hành). Bấm Bạn nhỏ chọn tên An/Bình trên thư; bấm Lá thư để kiểm. Tên An thì thư tới An; tên Bình thì trở về tay Bạn nhỏ.',
scripts:[[0,['flag'],S('Tên','An')],[2,['flag'],['go',-150,55]],[0,['click'],['either',E(V('Tên'),'Bình'),[S('Tên','An')],[S('Tên','Bình')]]],[2,['click'],['either',E(V('Tên'),'An'),[['go',150,55]],[['go',-150,55]]]]],
gestures:[T([H(2)],{Tên:'An',thirdX:150}),T([H(0),H(2)],{Tên:'Bình',thirdX:-150}),T([H(2),H(0),H(2)],{Tên:'Bình',thirdX:-150})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Tên'&&r[2]==='An',E(V('Tên'),'Bình'),'condition'),criteria:['Chọn tên trên thư','So đúng tên người nhận An','Thư đến hoặc trở lại vị trí gửi','Thư An bị trả','Kiểm Bình thay vì An.'],hint:'Tên khác:Đổi người nhận thành Bình.'
}
,{
id:'S267',bg:'khu-vuon',positions:[[65,-30],[165,-120],[-130,60]],sizes:[40,24,100],layers:[3,2,4],vars:['Đất'],guide:'Kéo Giọt nước từ trái đến gốc Mầm cây, giữ và thả tại rễ. Chạm cây khi thả thì đất ướt, thả nơi khác vẫn khô. Giọt biến mất sau lần tưới; cờ xanh thử lại.',
scripts:[[2,['flag'],['show'],['go',-130,60],S('Đất','Khô')],[2,['click'],['until',not(['pressed']),[['goMouse','_mouse_']]],['if',['touch','Mầm cây'],[S('Đất','Ướt')]],['hide']]],
gestures:[T([drag(2,[-130,60],[65,-30])],{Đất:'Ướt',thirdVisible:0}),T([drag(2,[-130,60],[-50,-40])],{Đất:'Khô',thirdVisible:0}),T([drag(2,[-130,60],[150,60])],{Đất:'Khô',thirdVisible:0})],
bug:s=>bad(s,r=>r[0]==='touch',['touch','Ếch'],'condition'),criteria:['Kéo giọt thật','Thử chạm gốc cây khi thả','Đất ướt nếu chạm, giọt biến mất','Tưới đúng vẫn khô','Thử chạm Ếch thay vì Mầm cây.'],hint:'Thử lại:Thêm nút tạo giọt mới.'
}
,{
id:'S280',bg:'khu-vuon',positions:[[0,-100],[170,-115],[-50,10],[50,10]],sizes:[25,25,100,100],layers:[4,3,3,3],vars:['Khe','Nới'],varPositions:{Khe:[6,6],Nới:[130,6]},guide:'Hai cọc rộng 20 bước, Thỏ rộng quy ước 45 bước. Kéo hai cọc theo trục x. Khe = khoảng cách hai tâm trừ 20 (âm nghĩa là hai cọc chồng nhau). Bấm Thỏ thử qua: khe phải lớn hơn 45; Rùa báo số bước cần nới (ít nhất 46). Cờ xanh đặt lại.',
scripts:[[2,['flag'],['go',-50,10],S('Khe',80),S('Nới',0)],[3,['flag'],['go',50,10]],[0,['flag'],['go',0,-100]],[2,['click'],['until',not(['pressed']),[['x',['mx']]]]],[3,['click'],['until',not(['pressed']),[['x',['mx']]]]],[0,['click'],S('Khe',M(abs(M(['ofX','x position','Cọc phải'],['ofX','x position','Cọc trái'])),20)),['either',G(V('Khe'),45),[S('Nới',0),['go',['/',A(['ofX','x position','Cọc trái'],['ofX','x position','Cọc phải']),2],-100],['glide',.5,['pos'],100]],[S('Nới',M(46,V('Khe'))),['go',0,-100]]]]],
gestures:[T([H(0),D(.8)],{Khe:80,Nới:0,x:0,y:100}),T([drag(2,[-50,10],[-20,10]),drag(3,[50,10],[20,10]),H(0)],{thirdX:-20,fourthX:20,Khe:20,Nới:26,y:-100}),T([drag(2,[-50,10],[-15,10]),H(0)],{Khe:45,Nới:1,y:-100}),T([drag(2,[-50,10],[-30,10]),H(0),D(.8)],{Khe:60,Nới:0,x:10,y:100})],
bug:s=>bad(s,r=>r[0]==='>'&&r[1]?.[1]==='Khe',G(V('Khe'),100),'condition'),criteria:['Kéo hai cọc thật theo trục ngang','Tính khe trừ bề rộng cọc','Chỉ qua khi khe lớn hơn thân; báo nới','Khe 80 vẫn bị chặn','Đổi điều kiện Khe>45 thành >100.'],hint:'Thỏ lớn:Thử thân rộng 55 bước.',printCompact:true
}
,{
id:'S281',bg:'lop-hoc',positions:[[-150,0],[175,-120],[0,0]],sizes:[24,24,100],layers:[4,3,1],vars:['Lệch','Ổn','Bước','Bận'],hiddenVars:['Bận','Bước'],varPositions:{'Lệch':[6,6],'Ổn':[135,6]},lists:{Dãy:[]},visibleLists:{Dãy:[340,6,130,110]},guide:'Giữ và kéo Rô-bốt theo chiều ngang, thả ở vị trí bất kỳ. Xa tâm hơn 30 bước, xe đi 20 bước/lượt; từ 30 đến 6 bước, đi 5 bước/lượt. Khi lệch không quá 5, xe dừng, chờ đứng yên đủ 3 nhịp rồi chốt độ lệch. Nhật ký Dãy ghi cỡ bước.',
scripts:[[0,['flag'],S('Bận',0),S('Lệch',150),S('Ổn',0),['go',-150,0],['wipe','Dãy']],[0,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Ổn',0),['wipe','Dãy'],['until',not(['pressed']),[['x',['mx']]]],['until',L(abs(['pos']),6),[['either',G(abs(['pos']),30),[S('Bước',20)],[S('Bước',5)]],['push',V('Bước'),'Dãy'],['either',L(['pos'],0),[['dx',V('Bước')]],[['dx',X(-1,V('Bước'))]]],['wait',.08]]],['repeat',3,[['wait',.12],C('Ổn',1)]],S('Lệch',abs(['pos'])),S('Bận',0)]]]],
gestures:[T([drag(0,[-150,0],[-83,0]),D(2)],{'Lệch':3,'Ổn':3,'Bận':0,x:-3,list:'20,20,20,5,5,5,5'}),T([drag(0,[-150,0],[28,0]),D(1.8)],{'Lệch':3,'Ổn':3,'Bận':0,x:3,list:'5,5,5,5,5'}),T([drag(0,[-150,0],[2,0]),D(.9)],{'Lệch':2,'Ổn':3,'Bận':0,x:2,list:''})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Bước'&&r[2]===5,S('Bước',10)),criteria:['Kéo và thả vị trí','Giảm cỡ bước khi gần tâm','Chờ 3 nhịp đứng yên rồi chốt lệch','Không giảm đủ tốc độ','Đổi bước gần tâm 5 thành 10.'],hint:'Chính xác hơn:Thử bước gần 2 và chốt lệch 2.',printCompact:true
}
,{
id:'S282',bg:'lop-hoc',positions:[[-150,-55],[150,-55],[-150,55],[0,-120],[0,60]],sizes:[25,25,75,100,100],layers:[3,3,4,4,2],vars:['Tên','Khẩn','Chờ','Kết quả','Bận'],hiddenVars:['Bận'],varPositions:{Tên:[6,6],Khẩn:[130,6],Chờ:[260,6],'Kết quả':[6,34]},guide:'Bấm Bạn nhỏ chọn tên An hoặc bỏ trống. Bấm Dấu khẩn bật/tắt. Bấm Lá thư gửi: có tên thì thư thường chờ 1 giây rồi đi; thư khẩn đi ngay. Thiếu tên, dù khẩn, thư về bàn kiểm ở giữa. Chờ hết lượt rồi chọn lại.',
scripts:[[0,['flag'],S('Tên','An'),S('Khẩn',0),S('Chờ',0),S('Kết quả','Chờ'),S('Bận',0)],[0,['click'],['if',E(V('Bận'),0),[['either',E(V('Tên'),'An'),[S('Tên','')],[S('Tên','An')]]]]],[3,['flag'],['wear','Một']],[3,['click'],['if',E(V('Bận'),0),[S('Khẩn',M(1,V('Khẩn'))),['nextCostume']]]],[2,['flag'],['go',-150,55]],[2,['click'],['if',E(V('Bận'),0),[S('Bận',1),['go',-150,55],S('Chờ',0),['either',E(V('Tên'),''),[['glide',.3,0,60],S('Kết quả','Thiếu tên')],[['if',E(V('Khẩn'),0),[S('Chờ',1),S('Kết quả','Đang chờ'),['wait',1]]],['glide',.3,150,55],S('Kết quả','Đã gửi')]],S('Bận',0)]]]],
gestures:[T([H(3),H(2),D(.75)],{Khẩn:1,Chờ:0,'Kết quả':'Đã gửi',thirdX:150,Bận:0}),T([H(2),D(1.8)],{Khẩn:0,Chờ:1,'Kết quả':'Đã gửi',thirdX:150,Bận:0}),T([H(0),H(3),H(2),D(.7)],{Khẩn:1,Chờ:0,'Kết quả':'Thiếu tên',thirdX:0,Bận:0}),T([H(0),H(2),D(.7)],{Khẩn:0,Chờ:0,'Kết quả':'Thiếu tên',thirdX:0})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Khẩn',E(V('Khẩn'),1),'condition'),criteria:['Chọn tên và dấu khẩn độc lập','Kiểm tên trước, thư thường chờ thực','Khẩn đi ngay; thiếu tên trở về kiểm','Thư khẩn vẫn phải chờ','Đổi Khẩn=0 thành Khẩn=1 ở nhánh chờ.'],hint:'Hai tên:Cho phép chọn An hoặc Bình và hai đích.',printCompact:true
}
,{
id:'S334',bg:'lop-hoc',positions:[[-165,-110],[165,-110],[-110,30],[0,30],[110,30]],sizes:[25,25,100,100,100],layers:[3,3,4,4,4],vars:['Lượt','Kết quả'],guide:'Sách có dấu sao đứng ở vị trí 1. Bấm Cú: cả ba sách đóng dấu, tráo lần lượt 1↔2, 2↔3, 1↔2. Nhìn cuốn cần tìm; chờ Lượt=2 rồi bấm sách chọn. Cuốn đúng mở lại dấu sao và chiếu đường đi bằng lời; sai báo thử cờ xanh.',
scripts:[[0,['click'],['if',E(V('Lượt'),0),[S('Lượt',1),['send','Tráo'],S('Lượt',2)]]],[2,['flag'],S('Lượt',0),S('Kết quả','Chờ'),['go',-110,30],['wear','Hai']],[3,['flag'],['go',0,30]],[4,['flag'],['go',110,30]],[2,['receive','Tráo'],['wear','Một'],['glide',.45,0,30],['glide',.45,110,30],['wait',.45]],[3,['receive','Tráo'],['glide',.45,-110,30],['wait',.45],['glide',.45,0,30]],[4,['receive','Tráo'],['wait',.45],['glide',.45,0,30],['glide',.45,-110,30]],[2,['click'],['if',E(V('Lượt'),2),[['wear','Hai'],S('Kết quả','Đúng'),['say','1 → 2 → 3 → 3']]]],[3,['click'],['if',E(V('Lượt'),2),[S('Kết quả','Sai')]]],[4,['click'],['if',E(V('Lượt'),2),[S('Kết quả','Sai')]]]],
gestures:[T([H(0),D(2),H(2)],{Lượt:2,'Kết quả':'Đúng',thirdX:110,fourthX:0,fifthX:-110,thirdWear:2,say:'1 → 2 → 3 → 3'}),T([H(0),D(2),H(3)],{Lượt:2,'Kết quả':'Sai',thirdWear:1}),T([H(0),D(2),H(4),H(2)],{Lượt:2,'Kết quả':'Đúng',thirdWear:2})],
bug:s=>bad(s,r=>r[0]==='glide'&&r[1]===.45&&r[2]===110,['glide',.45,-110,30]),criteria:['Nhìn sách có dấu trước khi tráo','Ba lần đổi chỗ thật, dấu được che','Chọn cuốn đúng và xem đường đi','Cuốn dấu đi sai chặng thứ hai','Đổi x của chặng 2 thành −110.'],hint:'Tráo khác:Đổi thứ tự ba lần tráo và đường đi.',printCompact:true
}
,{
id:'S335',bg:'duong-pho',positions:[[-80,-50],[170,-125],[-80,50],[0,0]],sizes:[19,24,100,100],layers:[4,3,3,1],vars:['Ô','Chọn','Kết quả'],hiddenVars:['Chọn'],lists:{XX:[-80,80,-80,80],YY:[-50,-50,50,50],Cạnh:['12','13','24'],Dãy:[]},visibleLists:{Dãy:[6,6,92,80]},varPositions:{Ô:[115,6],'Kết quả':[240,6]},guide:'Bảng có A (1) → B (2) hoặc C (3); B → D (4), C không có lối ra. Bấm ô để xe đi nếu có mũi tên đúng chiều. Không đi ngược. Nếu vào C, Mốc vàng hiện khoanh ngõ cụt. Cờ xanh về A; Dãy là đường đã đi.',
scripts:[[0,['flag'],['go',-80,-50],S('Ô',1),S('Kết quả','Chờ'),['wipe','Dãy'],['push',1,'Dãy']],[2,['flag'],['hide']],[3,['click'],S('Chọn',1),['if',G(['mx'],0),[C('Chọn',1)]],['if',G(['my'],0),[C('Chọn',2)]],['if',['contains',J(V('Ô'),V('Chọn')),'Cạnh'],[S('Ô',V('Chọn')),['push',V('Ô'),'Dãy'],['send','Đi']]]],[0,['receive','Đi'],['go',I(V('Ô'),'XX'),I(V('Ô'),'YY')],['if',E(V('Ô'),3),[S('Kết quả','Ngõ cụt'),['send','Cụt']]],['if',E(V('Ô'),4),[S('Kết quả','Đích')]]],[2,['receive','Cụt'],['show']]],
gestures:[T([P(80,-50,'Bảng đường'),P(-80,-50,'Bảng đường'),P(80,50,'Bảng đường')],{Ô:4,'Kết quả':'Đích',list:'1,2,4',x:80,y:50,thirdVisible:0}),T([P(-80,50,'Bảng đường'),P(80,50,'Bảng đường')],{Ô:3,'Kết quả':'Ngõ cụt',list:'1,3',x:-80,y:50,thirdVisible:1}),T([P(80,50,'Bảng đường')],{Ô:1,'Kết quả':'Chờ',list:'1',x:-80,y:-50,thirdVisible:0})],
bug:s=>bad(s,r=>r[0]==='contains'&&r[2]==='Cạnh',['contains',J(V('Chọn'),V('Ô')),'Cạnh'],'condition'),criteria:['Bấm ô thật trên sơ đồ','Kiểm cặp từ→đến trong danh sách cạnh','Không đi ngược, đánh dấu ngõ cụt','Xe không đi theo chiều đúng','Đảo thứ tự mã cạnh khi kiểm.'],hint:'Thêm cạnh:Cho C đi tới D nhưng không quay về A.',printCompact:true
}
,{
id:'S336',bg:'khu-vuon',positions:[[0,-90],[175,-125],[-130,65],[0,65],[130,65]],sizes:[26,25,100,100,100],layers:[4,3,3,3,3],vars:['Chọn','Đúng','Sai','Bận'],hiddenVars:['Bận','Chọn'],lists:{Mẫu:[1,3,1,2],Dãy:[],XX:[-130,0,130]},visibleLists:{Mẫu:[6,6,95,85],Dãy:[375,6,95,85]},varPositions:{Đúng:[120,6],Sai:[230,6]},guide:'Mẫu quả 1–3–1–2. Bấm quả cho rơi xuống; Giỏ chỉ chạy tới quả đúng tiếp theo để hứng. Quả sai rơi rồi trở lại, không dài thêm mẫu. Chờ hết mỗi lượt. Cờ xanh xóa dãy đã hứng.',
scripts:[[0,['flag'],S('Đúng',0),S('Sai',0),S('Bận',0),['wipe','Dãy'],['go',0,-90]],[2,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Chọn',1),['send','Rơi'],['glide',.3,-130,-90],['go',-130,65],S('Bận',0)]]],[3,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Chọn',2),['send','Rơi'],['glide',.3,0,-90],['go',0,65],S('Bận',0)]]],[4,['click'],['if',E(V('Bận'),0),[S('Bận',1),S('Chọn',3),['send','Rơi'],['glide',.3,130,-90],['go',130,65],S('Bận',0)]]],[0,['receive','Rơi'],['if',L(V('Đúng'),4),[['either',E(V('Chọn'),I(A(V('Đúng'),1),'Mẫu')),[['go',I(V('Chọn'),'XX'),-90],['push',V('Chọn'),'Dãy'],C('Đúng',1)],[C('Sai',1)]]]]]],
gestures:[T([H(2),D(.5),H(3),D(.5),H(4),D(.5),H(2),D(.5),H(3),D(.5)],{Đúng:4,Sai:1,list:'1,3,1,2',x:0,y:-90}),T([H(3),D(.5),H(4),D(.5)],{Đúng:0,Sai:2,list:'',x:0}),T([H(2),D(.5),H(2),D(.5),H(4),D(.5)],{Đúng:2,Sai:1,list:'1,3',x:130})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[1]==='Chọn',E(V('Chọn'),I(1,'Mẫu')),'condition'),criteria:['Đọc mẫu và chọn quả','Giỏ chạy tới quả đúng với thứ tự','Bỏ nhiễu, độ dài bằng số quả đúng','Chỉ so quả đầu','Luôn dùng phần tử 1 của Mẫu.'],hint:'Mẫu khác:Đổi thành 3–2–3–1.',printCompact:true
}
,{
id:'S341',bg:'ao-sen',positions:[[-170,-125],[175,-125],[0,0],[0,0],[-120,-90]],sizes:[23,25,100,100,100],layers:[3,3,5,1,4],pen:true,vars:['i','Trong','Ngoài','Bận','NX','NY'],hiddenVars:['i','Bận','NX','NY'],lists:{Dãy:[],DX:[25,-25,0,0],DY:[0,0,25,-25]},visibleLists:{Dãy:[355,6,118,95]},varPositions:{Trong:[6,6],Ngoài:[135,6]},guide:'Vòng an toàn bán kính 60. Kéo chốt dây neo đến vị trí muốn giữ. Bấm Thuyền cho dòng đổi 4 hướng, mỗi nhịp mô phỏng 1 giây (0,25 giây trên sân). Phao dịch 25 bước quanh neo theo hướng dòng, dây nối thật đến chốt. Đếm nhịp trong vòng (kể cả biên) và ngoài, mỗi lần bấm chạy 4 nhịp.',
scripts:[[4,['flag'],['go',-120,-90]],[4,['click'],['if',E(V('Bận'),0),[['until',not(['pressed']),[['goMouse','_mouse_']]]]]],[2,['flag'],S('Trong',0),S('Ngoài',0),S('Bận',0),['wipe','Dãy'],['clear'],['up'],['go',0,0]],[0,['click'],['if',E(V('Bận'),0),[S('Bận',1),['send','Dòng'],S('Bận',0)]]],[2,['receive','Dòng'],S('Trong',0),S('Ngoài',0),S('i',1),['wipe','Dãy'],['repeat',4,[S('NX',A(['ofX','x position','Chốt neo'],I(V('i'),'DX'))),S('NY',A(['ofY','y position','Chốt neo'],I(V('i'),'DY'))),['clear'],['up'],['go',['ofX','x position','Chốt neo'],['ofY','y position','Chốt neo']],['width',3],['penColor','#456f9d'],['down'],['glide',.25,V('NX'),V('NY')],['up'],['either',not(G(A(X(['pos'],['pos']),X(['height'],['height'])),3600)),[C('Trong',1),['push','Trong','Dãy']],[C('Ngoài',1),['push','Ngoài','Dãy']]],C('i',1)]]]],
gestures:[T([drag(4,[-120,-90],[0,0]),H(0),D(2)],{Trong:4,Ngoài:0,list:'Trong,Trong,Trong,Trong',thirdX:0,thirdY:-25,penLength:25}),T([drag(4,[-120,-90],[50,0]),H(0),D(2)],{Trong:3,Ngoài:1,list:'Ngoài,Trong,Trong,Trong',thirdX:50,thirdY:-25}),T([drag(4,[-120,-90],[90,0]),H(0),D(2)],{Trong:0,Ngoài:4,list:'Ngoài,Ngoài,Ngoài,Ngoài',thirdX:90,thirdY:-25})],
bug:s=>bad(s,r=>r[0]==='>'&&r[2]===3600,G(A(X(['pos'],['pos']),X(['height'],['height'])),400),'condition'),criteria:['Kéo chốt neo thật','Phao đi theo 4 dòng đổi hướng, vẽ dây','Đếm nhịp trong vòng theo khoảng cách hai chiều','Bán kính bị thu','So bình phương khoảng cách với 400 thay 3600.'],hint:'Dòng mạnh:Thử độ lệch 35 bước.',printCompact:true
}
,{
id:'S342',bg:'lop-hoc',positions:[[-170,-120],[170,-120],[-175,20],[0,20]],sizes:[25,25,100,100],layers:[3,3,4,1],vars:['i','Chọn','Trước','Cặp','Thừa','Bận'],hiddenVars:['i','Chọn','Trước','Bận'],lists:{Mặt:[2,3,4,3,2,4],Đã:[0,0,0,0,0,0]},varPositions:{Cặp:[6,6],Thừa:[130,6]},guide:'Sáu sách úp. Lật hai cuốn: phải cùng hình bìa và cùng tác giả mới dọn được cặp. Khác thì chờ xem rồi tự úp lại, Thừa tăng một lượt. Không bấm lại cuốn đang mở. Ba cặp đúng thì toàn kệ trống. Cờ xanh làm lại.',
scripts:[[2,['flag'],S('Cặp',0),S('Thừa',0),S('Trước',0),S('Bận',0),S('i',1),['repeat',6,[['replace',V('i'),0,'Đã'],C('i',1)]],['show'],['wear','Một'],['go',-175,20],['repeat',5,[['clone','_myself_'],['dx',70]]]],[2,['click'],['if',E(V('Bận'),0),[S('Chọn',A(1,['round',['/',A(['pos'],175),70]])),['if',and(E(I(V('Chọn'),'Đã'),0),not(E(V('Chọn'),V('Trước')))),[['wear',I(V('Chọn'),'Mặt')],['either',E(V('Trước'),0),[S('Trước',V('Chọn'))],[S('Bận',1),['wait',.5],['either',E(I(V('Chọn'),'Mặt'),I(V('Trước'),'Mặt')),[['replace',V('Chọn'),1,'Đã'],['replace',V('Trước'),1,'Đã'],C('Cặp',1)],[C('Thừa',1)]],S('Trước',0),['send','Úp'],S('Bận',0)]]]]]]],[2,['receive','Úp'],['either',E(I(A(1,['round',['/',A(['pos'],175),70]]),'Đã'),1),[['hide']],[['wear','Một']]]]],
gestures:[T([P(-175,20,'Sách'),P(105,20,'Sách'),D(.9),P(-105,20,'Sách'),P(35,20,'Sách'),D(.9),P(-35,20,'Sách'),P(175,20,'Sách'),D(.9)],{Cặp:3,Thừa:0,bookCount:0,bookCards:''}),T([P(-175,20,'Sách'),P(-105,20,'Sách'),D(.9)],{Cặp:0,Thừa:1,bookCount:6,bookCards:'-175:1,-105:1,-35:1,35:1,105:1,175:1'}),T([P(-175,20,'Sách'),P(-175,20,'Sách'),P(105,20,'Sách'),D(.9)],{Cặp:1,Thừa:0,bookCount:4,bookCards:'-105:1,-35:1,35:1,175:1'})],
bug:s=>bad(s,r=>r[0]==='='&&r[1]?.[0]==='item'&&r[1]?.[2]==='Mặt',E(I(V('Chọn'),'Mặt'),0),'condition'),criteria:['Lật hai cuốn thật','So cả mã hình và tác giả; bỏ cuốn đang mở','Dọn cặp trùng, sai úp lại và đếm Thừa','Không dọn cặp giống','So mã cuốn chọn với 0 thay mã cuốn trước.'],hint:'Kệ khác:Thay thứ tự sáu mã Mặt.',printCompact:true
}
,{
id:'S370',bg:'lop-hoc',positions:[[-150,-120],[150,-115],[0,0]],sizes:[24,24,100],layers:[3,3,4],vars:['Biết'],guide:'Bấm Cửa mặt trời để mở lối bí mật sang phòng đêm; bấm tiếp để quay về. Biết=1 và nhãn Đã biết lối giữ nguyên kể cả lúc quay lại. Cờ xanh xóa dấu đã biết.',
scripts:[[2,['flag'],S('Biết',0),['back','Ngày'],['say','']],[2,['click'],['back',M(3,['sky','number'])],S('Biết',1),['say','Đã biết lối']]],
gestures:[T([H(2)],{Biết:1,back:2,say:'Đã biết lối'}),T([H(2),H(2)],{Biết:1,back:1}),T([H(2),H(2),H(2)],{Biết:1,back:2})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Biết'&&r[2]===1,S('Biết',0)),criteria:['Bấm cửa để đi và về','Ghi lối đã biết','Khi quay lại dấu không mất','Không ghi lối','Gán Biết=0 khi mở.'],hint:'Lối thứ hai:Thêm một dấu đã biết khác.'
}
,{
id:'S377',bg:'khu-vuon',positions:[[-140,-55],[170,-125],[-140,-90]],sizes:[22,25,100],layers:[4,3,3],vars:['Còn'],guide:'Bấm bậc kế tiếp ở phía trên phải để Thỏ nhảy. Sau mỗi bước, bậc nằm cách Thỏ hai nhịp biến mất; không nhảy ngược. Lên bậc 4 còn đúng hai bậc. Cờ xanh tạo lại.',
scripts:[[0,['flag'],['go',-140,-55],S('Còn',4)],[2,['flag'],['go',-140,-90],['repeat',3,[['clone','_myself_'],['dx',70],['dy',55]]]],[2,['click'],['if',E(['pos'],A(['ofX','x position','Thỏ'],70)),[['send','Nhảy']]]],[0,['receive','Nhảy'],['dx',70],['dy',55],['send','Mất']],[2,['receive','Mất'],['if',E(['pos'],M(['ofX','x position','Thỏ'],140)),[['hide'],C('Còn',-1)]]]],
gestures:[T([P(-70,-35,'Bậc'),P(0,20,'Bậc'),P(70,75,'Bậc')],{Còn:2,x:70,y:110,stepCount:2}),T([P(0,20,'Bậc'),P(-70,-35,'Bậc')],{Còn:4,x:-70,y:0,stepCount:4}),T([P(-70,-35,'Bậc'),P(-140,-90,'Bậc'),P(0,20,'Bậc')],{Còn:3,x:0,y:55,stepCount:3})],
bug:s=>bad(s,r=>r[0]==='-'&&r[2]===140,M(['ofX','x position','Thỏ'],210)),criteria:['Chọn đúng bậc kế tiếp','Bậc cũ mất sau hai bước','Không quay ngược, số còn đúng','Bậc mất quá muộn','Trừ 210 thay vì 140.'],hint:'Bậc dài:Thử mất sau ba nhịp.',printCompact:true
}
,{
id:'S378',bg:'lop-hoc',positions:[[-160,-120],[160,-120],[-90,25],[90,25]],sizes:[25,25,90,90],layers:[3,3,4,4],vars:['Tầng','Chữ','Mật'],hiddenVars:['Chữ'],lists:{Mẫu:['A','B','A']},guide:'Cửa mặt trời là A, cửa trăng là B. Mật mã ba tầng theo gợi ý: A, B, A. Bấm từng chữ đúng để ghép Mật và qua tầng; sai xóa Mật và về tầng 1. Tầng 4 nghĩa là ba khóa đã mở.',
scripts:[[0,['flag'],S('Tầng',1),S('Mật','')],[2,['click'],S('Chữ','A'),['send','Kiểm']],[3,['click'],S('Chữ','B'),['send','Kiểm']],[1,['receive','Kiểm'],['if',L(V('Tầng'),4),[['either',E(V('Chữ'),I(V('Tầng'),'Mẫu')),[S('Mật',J(V('Mật'),V('Chữ'))),C('Tầng',1)],[S('Mật',''),S('Tầng',1)]]]]]],
gestures:[T([H(2),H(3),H(2)],{Tầng:4,Mật:'ABA'}),T([H(3),H(2),H(2)],{Tầng:1,Mật:''}),T([H(2),H(3)],{Tầng:3,Mật:'AB'}),T([H(2),H(3),H(3),H(2)],{Tầng:2,Mật:'A'})],
bug:s=>bad(s,r=>r[0]==='item'&&r[2]==='Mẫu',I(1,'Mẫu')),criteria:['Chọn A/B theo tầng','So ký tự với mẫu từng tầng; ghép thứ tự','Sai đặt lại; đúng mở đủ 3','Chỉ so chữ đầu','Luôn lấy phần tử 1 của Mẫu.'],hint:'Mã mới:Đổi Mẫu thành B–A–B.'
}
,{
id:'S391',bg:'duong-pho',positions:[[-140,-65],[175,-125],[-140,15],[0,15],[140,15]],sizes:[24,25,100,100,100],layers:[4,3,3,3,3],vars:['Trạm','Giờ','Kết quả','Bận','i','Chọn'],hiddenVars:['Bận','i','Chọn'],lists:{Đã:[0,0,0],Chi:[5,6,4],XX:[-140,0,140,195],Dãy:[],Trước:[]},visibleLists:{Dãy:[6,6,95,90],Trước:[375,6,95,90]},varPositions:{Trạm:[112,6],Giờ:[225,6],'Kết quả':[112,34]},guide:'Thỏ bắt đầu trạm 1 với 8 giờ mô phỏng. Bấm trạm đang đứng để nhận +3 giờ một lần (trạm khác không tính). Bấm Thỏ đi chặng kế với chi phí 5,6,4 giờ; thiếu thì dừng, có thể nhận tiếp sức chưa dùng rồi thử. Xe bắt đầu lượt mới, lưu Dãy giờ còn từng chặng vào Trước.',
scripts:[[0,['flag'],S('Bận',0),['wipe','Trước'],['send','Mới']],[0,['receive','Mới'],S('Trạm',1),S('Giờ',8),S('Kết quả','Chờ'),['wipe','Dãy'],S('i',1),['repeat',3,[['replace',V('i'),0,'Đã'],C('i',1)]],['go',-140,-65]],[1,['click'],['if',E(V('Bận'),0),[['wipe','Trước'],S('i',1),['repeat',['length','Dãy'],[['push',I(V('i'),'Dãy'),'Trước'],C('i',1)]],['send','Mới']]]],[2,['click'],S('Chọn',1),['send','Nạp']],[3,['click'],S('Chọn',2),['send','Nạp']],[4,['click'],S('Chọn',3),['send','Nạp']],[0,['receive','Nạp'],['if',and(and(E(V('Bận'),0),E(V('Chọn'),V('Trạm'))),E(I(V('Chọn'),'Đã'),0)),[['replace',V('Chọn'),1,'Đã'],C('Giờ',3)]]],[0,['click'],['if',and(E(V('Bận'),0),L(V('Trạm'),4)),[['either',not(L(V('Giờ'),I(V('Trạm'),'Chi'))),[S('Bận',1),C('Giờ',X(-1,I(V('Trạm'),'Chi'))),C('Trạm',1),['glide',.3,I(V('Trạm'),'XX'),-65],['push',V('Giờ'),'Dãy'],S('Kết quả','Đi'),['if',E(V('Trạm'),4),[S('Kết quả','Đích')]],S('Bận',0)],[S('Kết quả','Thiếu giờ')]]]]]],
gestures:[T([H(2),H(2),H(0),D(.6),H(3),H(0),D(.6),H(4),H(0),D(.6)],{Trạm:4,Giờ:2,'Kết quả':'Đích',list:'6,3,2',x:195}),T([H(3),H(0),D(.6),H(0)],{Trạm:2,Giờ:3,'Kết quả':'Thiếu giờ',list:'3',x:0}),T([H(2),H(0),D(.6),H(3),H(0),D(.6),H(1),H(0),D(.6)],{Trạm:2,Giờ:3,list:'3',previousList:'6,3',x:0})],
bug:s=>bad(s,r=>r[0]==='replace'&&r[2]===1&&r[3]==='Đã',['replace',V('Chọn'),0,'Đã']),criteria:['Chọn đúng trạm đang đứng','Nhận cộng giờ mỗi trạm một lần và trừ chặng','Dừng thiếu giờ, lưu lượt trước để so sánh','Nhận thêm nhiều lần','Không đánh dấu trạm đã nhận.'],hint:'Chi phí khác:Thử chặng giữa 8 giờ.',printCompact:true
}
,{
id:'S392',bg:'bien-dao',positions:[[-20,-90],[170,-125],[80,-90],[-20,90]],sizes:[25,25,100,100],layers:[4,3,4,1],vars:['Vùng','Gió','Buồm','Sai lệch','Kết quả','Bận'],hiddenVars:['Bận'],lists:{Dãy:[]},visibleLists:{Dãy:[355,6,118,90]},varPositions:{Vùng:[6,6],Gió:[135,6],Buồm:[6,34],'Sai lệch':[135,34],'Kết quả':[6,62]},guide:'Bốn vùng, ngày gió +30, đêm gió −30. Bấm Cá đổi buồm −20/+20. Bấm Thuyền đi một vùng: thuyền dịch gió + buồm, phao chỉ trôi theo gió; cả hai tiến 45 bước. Nền đổi ngày/đêm và gió đảo. Dãy ghi gió:buồm mỗi vùng. Đủ 4 vùng, lệch khỏi x=−20 không quá 30 là tới đích.',
scripts:[[0,['flag'],['back','Ngày'],['go',-20,-90],S('Vùng',0),S('Gió',30),S('Buồm',-20),S('Sai lệch',0),S('Kết quả','Chờ'),S('Bận',0),['wipe','Dãy']],[2,['flag'],['go',80,-90]],[1,['click'],['if',E(V('Bận'),0),[S('Buồm',X(-1,V('Buồm')))]]],[0,['click'],['if',and(E(V('Bận'),0),L(V('Vùng'),4)),[S('Bận',1),['together','Trôi'],['glide',.3,A(['pos'],A(V('Gió'),V('Buồm'))),A(['height'],45)],['push',J(V('Gió'),J(':',V('Buồm'))),'Dãy'],C('Vùng',1),S('Gió',X(-1,V('Gió'))),['back',M(3,['sky','number'])],S('Sai lệch',abs(A(['pos'],20))),['if',E(V('Vùng'),4),[['either',L(V('Sai lệch'),31),[S('Kết quả','Đích')],[S('Kết quả','Lệch')]]]],S('Bận',0)]]],[2,['receive','Trôi'],['glide',.3,A(['pos'],V('Gió')),A(['height'],45)]]],
gestures:[T([H(0),D(.6),H(1),H(0),D(.6),H(1),H(0),D(.6),H(1),H(0),D(.6)],{Vùng:4,Gió:30,Buồm:20,'Sai lệch':0,'Kết quả':'Đích',list:'30:-20,-30:20,30:-20,-30:20',x:-20,y:90,thirdX:80,thirdY:90,back:1}),T([H(0),D(.6),H(0),D(.6),H(0),D(.6),H(0),D(.6)],{Vùng:4,'Sai lệch':80,'Kết quả':'Lệch',list:'30:-20,-30:-20,30:-20,-30:-20',x:-100,thirdX:80,back:1}),T([H(1),H(0),D(.6)],{Vùng:1,Gió:-30,Buồm:20,'Sai lệch':50,list:'30:20',x:30,y:-45,thirdX:110,thirdY:-45,back:2})],
bug:s=>bad(s,r=>r[0]==='set'&&r[1]==='Gió'&&Array.isArray(r[2]),S('Gió',V('Gió'))),criteria:['Chọn hướng buồm từng vùng','Phao và thuyền dịch thực theo gió, cảnh đổi','Lưu dấu, đo lệch và đích sau 4 vùng','Gió không đảo','Gán Gió bằng chính Gió.'],hint:'Gió mạnh:Thử gió 40 và buồm 30.',printCompact:true
}
];
};
