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
];
};
