module.exports=({V,E,L,G,A,M,X,abs,J,S,C,I,H,T,D,P,findPath})=>{
const bad=(s,p,w,kind='variable')=>({path:findPath(s,p),kind,wrong:w});
const and=(a,b)=>['và',a,b],not=a=>['not',a],or=(a,b)=>['hoặc',a,b];
return [
{
id:'S021',bg:'khu-vuon',positions:[[80,0],[-170,-115],[0,0]],sizes:[26,28,100],vars:['Chiều','Góc','Bận'],hiddenVars:['Bận'],
guide:'Bấm Bạn nhỏ chọn chiều (+30 hay -30). Bấm Hoa, Ong bay 12 nhịp quanh tâm, bán kính 80 không đổi. Hoa sáng khi đủ vòng. Cờ xanh đặt lại.',
scripts:[
[1,['flag'],S('Chiều',30),S('Góc',90),S('Bận',0)],
[1,['click'],['if',E(V('Bận'),0),[S('Chiều',X(-1,V('Chiều')))]]],
[2,['click'],['if',E(V('Bận'),0),[S('Bận',1),['together','Bắt đầu']]]],
[2,['receive','Bắt đầu'],['effect','brightness',0],['send','Vòng'],['effect','brightness',35],S('Bận',0)],
[0,['receive','Vòng'],['repeat',12,[C('Góc',V('Chiều')),['go',X(80,['math','sin',V('Góc')]),X(80,['math','cos',V('Góc')])],['wait',.12]]]]
],
gestures:[T([H(2),D(2.3)],{Chiều:30,Góc:450,x:80,y:0}),T([H(1),H(2),D(2.3)],{Chiều:-30,Góc:-270,x:80,y:0}),T([H(2),D(2.3),H(1),H(2),D(2.3)],{Chiều:-30,Góc:90,x:80,y:0})],
bug:s=>bad(s,r=>r[0]==='repeat'&&r[1]===12,['repeat',11,s[4][2][2]],'variable'),
criteria:['Chọn chiều quay trước khi bắt đầu','Mỗi nhịp đổi góc theo chiều và giữ bán kính 80','Đủ 12 nhịp, hoa sáng và trở về điểm đầu','Vòng không kín · thiếu một nhịp','Lặp 11 thay vì 12.'],hint:'Đổi bán kính:Thử 60 bước và giữ đủ 12 nhịp.'
},
{
id:'S022',bg:'duong-pho',positions:[[0,-145],[-180,-90],[0,-90]],sizes:[22,23,48],layers:[3,4,1],vars:['Chờ','Mốc xe'],guide:'Bấm vạch sang đường. Xe đi từ trái sang phải; bạn đứng nguyên ở lề cho đến khi xe tới x=170, rồi mới sang. Bấm lại thử lượt khác. Khi xe chưa đến đích bạn không bước; Mốc xe lưu x của xe lúc bắt đầu sang.',
scripts:[
[2,['flag'],S('Chờ',0),S('Mốc xe',0)],
[2,['click'],['if',E(V('Chờ'),0),[S('Chờ',1),['together','Bắt đầu']]]],
[2,['receive','Bắt đầu'],['together','Qua phố'],['wait',.1],['waitFor',E(['ofX','x position','Xe nhỏ'],170)],S('Mốc xe',['ofX','x position','Xe nhỏ']),['send','Bước'],S('Chờ',0)],
[1,['receive','Qua phố'],['go',-180,-90],['glide',1.5,170,-90]],
[0,['receive','Qua phố'],['go',0,-145]],
[0,['receive','Bước'],['glide',.6,0,-30],['say','An toàn']]
],
gestures:[T([H(2),D(2.8)],{Chờ:0,y:-30,other:170,'Mốc xe':170,say:'An toàn'}),T([H(2),D(.25)],{Chờ:1,y:-145}),T([H(2),D(.2),H(2),D(2.8)],{Chờ:0,y:-30,other:170,'Mốc xe':170})],
bug:s=>bad(s,r=>r[0]==='='&&r[2]===170&&r[1]?.[0]==='ofX',G(['ofX','x position','Xe nhỏ'],-190),'condition'),criteria:['Xe chạy thật sau khi bấm vạch','Bạn chờ ở lề khi xe chưa tới x=170','Xe qua rồi bạn mới sang; lượt mới đưa về lề','Qua sớm · ngưỡng sai','Đổi điều kiện x=170 thành x>-190.'],hint:'Chờ lâu hơn:Cho xe chạy 2.5 giây, thử lại lúc giữa đường.'
},
{
id:'S023',bg:'bien-dao',positions:[[-145,-65],[0,-135],[0,-5]],sizes:[27,21,38],vars:['Trôi'],guide:'Kéo Cá theo hàng ngang từ x=-100 tới 100 để chỉnh dòng nước. Độ trôi bằng x Cá chia 10. Bấm thuyền: từ bờ trái, chèo 4 nhịp, mỗi nhịp 30 cộng Trôi; Phao ở phía trên đánh dấu cột x thuyền dạt tới.',
scripts:[
[1,['flag'],S('Trôi',0),['go',0,-135]],
[0,['flag'],['go',-145,-65]],
[2,['flag'],['go',0,-5]],
[1,['click'],['until',not(['pressed']),[['x',['mx']]]],S('Trôi',['/', ['pos'],10])],
[0,['click'],['go',-145,-65],['repeat',4,[['dx',A(30,V('Trôi'))],['wait',.2]]],['send','Dạt']],
[2,['receive','Dạt'],['x',['ofX','x position','Thuyền buồm']]]
],
gestures:[T([{drag:[[0,-135],[50,-135],[100,-135]],startActor:1},H(0),D(1.3)],{Trôi:10,x:15,thirdX:15}),T([{drag:[[0,-135],[-50,-135],[-100,-135]],startActor:1},H(0),D(1.3)],{Trôi:-10,x:-65,thirdX:-65}),T([H(0),D(1.3)],{Trôi:0,x:-25,thirdX:-25})],
bug:s=>bad(s,r=>r[0]==='+'&&r[1]===30,M(30,V('Trôi'))),criteria:['Kéo Cá chỉnh dòng theo hai hướng','Mỗi nhịp chèo cộng độ trôi thực tế','Phao đánh dấu đúng điểm dạt của thuyền','Nước ngược · trừ độ trôi','Thay cộng Trôi thành trừ.'],hint:'Dòng mạnh:Thử chia x cho 5 và so các điểm dạt.'
},
{
id:'S028',bg:'dong-co',positions:[[-160,-85],[160,85],[0,0]],sizes:[25,25,55],vars:['Cao','Gặp','Bận'],hiddenVars:['Bận'],
guide:'Bấm Bướm chọn độ cao đối xứng 85 hoặc 40. Bấm Mốc cho cả hai bay chéo tới tâm; khi gặp tại tâm, đổi làn, Chim tới phải trên và Bướm tới trái dưới. Mốc xác nhận một giao điểm.',
scripts:[
[2,['flag'],S('Cao',85),S('Gặp',0),S('Bận',0)],
[1,['click'],['if',E(V('Bận'),0),[S('Cao',M(125,V('Cao'))),['send','Đặt']]]],
[2,['click'],['if',E(V('Bận'),0),[S('Bận',1),['together','Bắt đầu']]]],
[2,['receive','Bắt đầu'],S('Gặp',0),['send','Đặt'],['send','Tâm'],S('Gặp',1),['say','Giao điểm (0,0)'],['send','Đổi làn'],S('Bận',0)],
[0,['receive','Đặt'],['go',-160,M(0,V('Cao'))]],
[1,['receive','Đặt'],['go',160,V('Cao')]],
[0,['receive','Tâm'],['glide',.8,0,0]],
[1,['receive','Tâm'],['glide',.8,0,0]],
[0,['receive','Đổi làn'],['glide',.8,160,V('Cao')]],
[1,['receive','Đổi làn'],['glide',.8,-160,M(0,V('Cao'))]]
],
gestures:[T([H(2),D(2.5)],{Cao:85,Gặp:1,x:160,y:85,other:-160,otherY:-85}),T([H(1),H(2),D(2.5)],{Cao:40,Gặp:1,x:160,y:40,other:-160,otherY:-40}),T([H(2),D(.15),H(2),D(2.5)],{Gặp:1,Bận:0,x:160,y:85,other:-160,otherY:-85})],
bug:s=>bad(s,r=>r[0]==='glide'&&r[2]===160,['glide',.8,160,M(0,V('Cao'))]),criteria:['Chọn độ cao đối xứng của hai bạn','Hai bạn tới tâm cùng lúc, mốc xác nhận gặp','Sau tâm đi chéo đổi làn, không chồng lượt','Đổi làn hụt · sai độ cao','Đích Chim lấy -Cao thay Cao.'],hint:'Giao điểm mới:Đổi mốc sang x=20 rồi sửa hai đường tới đó.'
},
{
id:'S029',bg:'khu-vuon',positions:[[-90,-135],[170,-130],[-90,-60],[90,-60],[0,60]],sizes:[20,24,65,65,65],layers:[5,1,2,3,4],pen:true,vars:['Đã','Dài','Chọn','Đầu'],hiddenVars:['Chọn','Đầu'],lists:{Dãy:[]},
guide:'Chạm ba hoa theo thứ tự tùy chọn. Hoa đầu đặt Ong vào tâm, hai hoa sau nối nét từ tâm trước. Chạm lại hoa đã chọn không thêm lượt. Đủ ba hoa, Ong về tâm hoa đầu và hiện tổng độ dài từng đoạn. Bướm xóa lượt.',
scripts:[
[1,['flag'],['send','Mới']],
[1,['click'],['send','Mới']],
[0,['receive','Mới'],['clear'],['up'],['penColor','#e8b044'],['width',3],['go',-90,-135],S('Đã',0),S('Dài',0),['wipe','Dãy']],
[2,['click'],S('Chọn','Hoa'),['send','Nối']],
[3,['click'],S('Chọn','Hoa phải'),['send','Nối']],
[4,['click'],S('Chọn','Hoa trên'),['send','Nối']],
[0,['receive','Nối'],['if',and(L(V('Đã'),3),not(['contains',V('Chọn'),'Dãy'])),[['either',E(V('Đã'),0),[S('Đầu',V('Chọn')),['goMouse',V('Chọn')],['down']],[C('Dài',['distance',V('Chọn')]),['goMouse',V('Chọn')]]],['push',V('Chọn'),'Dãy'],C('Đã',1),['if',E(V('Đã'),3),[C('Dài',['distance',V('Đầu')]),['goMouse',V('Đầu')],['up']]]]]]
],
gestures:[T([H(2),H(3),H(4)],{Đã:3,Dài:480,x:-90,y:-60,penLength:480}),T([H(2),H(2),H(3)],{Đã:2,Dài:180,x:90,y:-60,penLength:180}),T([H(3),H(4),H(2)],{Đã:3,Dài:480,x:90,y:-60,penLength:480}),T([H(2),H(3),H(4),H(1)],{Đã:0,Dài:0,x:-90,y:-135,penLength:0})],
bug:s=>bad(s,r=>r[0]==='goMouse'&&r[1]?.[1]==='Đầu',['go',0,-60]),criteria:['Chạm ba hoa khác nhau, nhớ hoa chọn đầu tiên','Ong nối các tâm bằng nét thật và cộng khoảng cách từng đoạn','Khép về tâm đầu, chu vi 180+150+150=480, xóa lượt','Vườn hở · về sai tâm','Đổi đích về x=0 thay tâm đầu.'],hint:'Tam giác mới:Kéo tâm hoa trên trong trình sửa, kiểm chu vi mới.',printCompact:true
},
{
id:'S064',bg:'bien-dao',altBg:'duoi-bien',positions:[[-120,35],[120,-95],[0,110]],sizes:[28,28,65],vars:[],
guide:'Bấm Cá: cá lặn, phông đổi thành đáy biển, Rùa chào. Bấm Phao: cá trở về mặt biển. Cờ xanh bắt đầu ở trên mặt biển.',
scripts:[
[0,['flag'],['back','Ngày'],['go',-120,35]],
[0,['click'],['glide',.6,-120,-70],['back','Đêm'],['send','Chào']],
[1,['receive','Chào'],['say','Chào Cá dưới biển!']],
[2,['click'],['back','Ngày'],['send','Lên']],
[0,['receive','Lên'],['go',-120,35]]
],
gestures:[T([H(0),D(1)],{back:2,y:-70,say:'Chào Cá dưới biển!'}),T([H(0),D(1),H(2)],{back:1,y:35}),T([H(2),H(0),D(1)],{back:2,y:-70})],
bug:s=>bad(s,r=>r[0]==='back'&&r[1]==='Đêm',['back','Ngày']),criteria:['Cá lặn thật xuống dưới','Phông chuyển sang đáy biển và Rùa chào','Phao đưa Cá về mặt biển, thử lại được','Lặn sai cảnh · giữ mặt biển','Đổi phông Ngày thay Đêm khi lặn.'],hint:'Lặn sâu:Thử y=-110 rồi đưa Cá về chỗ cũ.'
},
{
id:'S065',bg:'nui-rung',altBg:'bien-dao',positions:[[-145,-65],[145,-65],[0,0]],sizes:[28,28,90],vars:[],
guide:'Vé có hai mặt xanh Vườn và vàng Biển. Bấm vé lật mặt, phông đổi tới điểm đến tương ứng. Bạn nhỏ và Rô-bốt dùng cùng vé; bấm lại để trở về.',
scripts:[
[2,['flag'],['wear','Một'],['back','Ngày']],
[2,['click'],['nextCostume'],['either',E(['costume', 'number'],2),[['back','Đêm'],['say','Biển']],[['back','Ngày'],['say','Vườn']]]]
],
gestures:[T([H(2)],{thirdWear:2,back:2,say:'Biển'}),T([H(2),H(2)],{thirdWear:1,back:1,say:'Vườn'}),T([H(2),H(2),H(2)],{thirdWear:2,back:2,say:'Biển'})],
bug:s=>bad(s,r=>r[0]==='back'&&r[1]==='Đêm',['back','Ngày']),criteria:['Lật mặt vé thật mỗi lần bấm','Màu và tên khớp điểm đến','Đổi đúng hai phông và quay lại được','Vé nhầm cảnh · màu không khớp','Giữ phông Vườn khi vé Biển.'],hint:'Thêm điểm đến:Vẽ mặt vé thứ ba và thêm cảnh.'
},
{
id:'S070',bg:'dong-co',positions:[[-140,-45],[145,-45],[0,-95],[0,90]],sizes:[28,28,70,55],vars:['Bận'],hiddenVars:[],guide:'Bấm cửa trăng: trời tối, Cú kể câu chuyện, Chim kể tiếp, rồi trời sáng và sách khép. Bấm lại giữa lúc kể không mở lượt mới. Bấm cửa trăng lần nữa khi bình minh để thử lại.',
scripts:[
[3,['flag'],S('Bận',0),['back','Ngày']],
[3,['click'],['if',E(V('Bận'),0),[S('Bận',1),['together','Chuyện']]]],
[3,['receive','Chuyện'],['back','Đêm'],['send','Kể'],['back','Ngày'],['send','Khép'],S('Bận',0)],
[0,['receive','Kể'],['say','Đêm có trăng sáng.'],['wait',1.2],['say','']],
[1,['receive','Khép'],['say','Bình minh rồi!'],['wait',.7]],
[2,['flag'],['wear','Hai']],
[2,['receive','Kể'],['wear','Một']],
[2,['receive','Khép'],['wear','Hai']]
],
gestures:[T([H(3),D(3)],{back:1,thirdWear:2,Bận:0}),T([H(3),D(.25)],{back:2,thirdWear:1,Bận:1}),T([H(3),D(.25),H(3),D(3)],{back:1,thirdWear:2})],
bug:s=>bad(s,r=>r[0]==='back'&&r[1]==='Ngày'&&r===s[2][4],['back','Đêm']),criteria:['Cửa trăng mở cảnh đêm thật','Lời kể xen giữa hai lần chuyển cảnh, không chồng lượt','Bình minh đóng sách','Câu chuyện chưa sáng · đêm kéo dài','Dùng phông Đêm khi kết thúc chuyện.'],hint:'Kể dài:Đổi thời gian kể thành 2 giây và kiểm sách.'
},
{
id:'S079',bg:'san-khau-nhac',positions:[[-105,0],[155,-40],[0,-110]],sizes:[36,28,65],layers:[2,1,4],vars:['Đeo'],
guide:'Kéo mặt nạ vào gần tâm Thỏ trong 35 bước: Thỏ đổi trang phục, nói như vai Cáo. Kéo mặt nạ ra xa thì Thỏ trở lại và nói lời thật. Không dùng âm thanh; lời thoại và dáng giúp nhận biết vai.',
scripts:[
[2,['flag'],S('Đeo',0),['go',0,-110]],
[2,['click'],['until',not(['pressed']),[['goMouse','_mouse_']]],['either',L(['distance','Thỏ'],35),[S('Đeo',1),['go',-105,0]],[S('Đeo',0),['go',0,-110]]],['send','Vai']],
[0,['flag'],['wear','Một']],
[0,['receive','Vai'],['either',E(V('Đeo'),1),[['wear','Hai'],['say','Gừ, ta là Cáo!']],[['wear','Một'],['say','Mình là Thỏ.']]]],
[1,['click'],['say','Nhìn mặt nạ để đoán vai.']]
],
gestures:[T([{drag:[[0,-110],[-45,-55],[-105,0]],startActor:2}],{Đeo:1,wear:2,thirdX:-105,thirdY:0,say:'Gừ, ta là Cáo!'}),T([{drag:[[0,-110],[40,-70],[100,0]],startActor:2}],{Đeo:0,wear:1,thirdX:0,thirdY:-110,say:'Mình là Thỏ.'}),T([{drag:[[0,-110],[-45,-55],[-105,0]],startActor:2},{drag:[[-105,0],[-25,-60],[0,-110]],startActor:2}],{Đeo:0,wear:1,thirdX:0,thirdY:-110})],
bug:s=>bad(s,r=>r[0]==='<'&&r[2]===35,G(['distance','Thỏ'],35),'condition'),criteria:['Mặt nạ đi theo chuột và đo khoảng cách tới Thỏ','Đeo đổi trang phục và lời thoại có nội dung khác','Tháo trả đúng vai, không phụ thuộc loa','Mặt nạ ngược · xa mới đeo','Đổi < thành > ở điều kiện khoảng cách.'],hint:'Vùng chạm:Đổi ngưỡng 35 thành 20 rồi thử gần/xa.'
},
{
id:'S092',bg:'lop-hoc',positions:[[-175,-80],[170,-80],[0,-110],[-130,65],[0,65],[130,65]],sizes:[25,25,70,95,95,95],vars:['Người','Báo'],lists:{Dãy:[]},visibleLists:{Dãy:[150,130,180,80]},
guide:'Ba thẻ: Mai mang sách, Nam mang bút, Bạn ấy giúp lớp. Bấm thẻ đầu hoặc thứ hai để nhắc tên; chỉ được đặt câu Bạn ấy sau khi nhắc đúng một người. Lá thư đọc lời nhắn hoàn chỉnh. Nếu nhắc cả hai tên thì đại từ mơ hồ, phải xóa bằng Bạn nhỏ và thử lại.',
scripts:[
[0,['flag'],['send','Xóa']],
[0,['click'],['send','Xóa']],
[2,['receive','Xóa'],S('Người',''),S('Báo','Chọn tên'),['wipe','Dãy'],['wear','Một'],['say','']],
[3,['click'],['if',and(L(['length','Dãy'],2),not(['contains','Mai mang sách','Dãy'])),[['push','Mai mang sách','Dãy'],['either',E(V('Người'),''),[S('Người','Mai')],[S('Người','Mơ hồ')]]]]],
[4,['click'],['if',and(L(['length','Dãy'],2),not(['contains','Nam mang bút','Dãy'])),[['push','Nam mang bút','Dãy'],['either',E(V('Người'),''),[S('Người','Nam')],[S('Người','Mơ hồ')]]]]],
[5,['click'],['either',or(E(V('Người'),'Mai'),E(V('Người'),'Nam')),[['if',not(['contains','Bạn ấy giúp lớp','Dãy']),[['push','Bạn ấy giúp lớp','Dãy'],S('Báo',J('Bạn ấy = ',V('Người')))]]],[S('Báo','Thiếu hoặc mơ hồ')]]],
[2,['click'],['either',and(E(['length','Dãy'],2),or(E(V('Người'),'Mai'),E(V('Người'),'Nam'))),[['wear','Hai'],['say',J('Đọc: ',V('Người'))]],[['say','Hãy sắp lại câu']]]],
[1,['click'],['say','Tên đứng trước đại từ.']]
],
gestures:[T([H(5),H(2)],{Người:'',Báo:'Thiếu hoặc mơ hồ',list:'',thirdWear:1,say:'Hãy sắp lại câu'}),T([H(3),H(5),H(2)],{Người:'Mai',Báo:'Bạn ấy = Mai',list:'Mai mang sách,Bạn ấy giúp lớp',thirdWear:2,say:'Đọc: Mai'}),T([H(4),H(5),H(2)],{Người:'Nam',Báo:'Bạn ấy = Nam',list:'Nam mang bút,Bạn ấy giúp lớp',thirdWear:2}),T([H(3),H(4),H(5),H(2)],{Người:'Mơ hồ',Báo:'Thiếu hoặc mơ hồ',list:'Mai mang sách,Nam mang bút',thirdWear:1})],
bug:s=>bad(s,r=>r[0]==='hoặc'&&r[1]?.[2]==='Mai',or(E(V('Người'),''),E(V('Người'),'Nam')),'condition'),criteria:['Thẻ tên ghi danh sách theo thứ tự, không lặp','Đại từ chỉ hợp lệ khi đã nhắc đúng một người','Mở thư nếu lời nhắn rõ; xóa được để sửa','Đại từ vô chủ · nhận câu khi chưa có tên','Điều kiện nhận đại từ cho phép Người trống.'],hint:'Thêm câu:Viết câu mới có đại từ em, quy định người được nhắc trước.',printCompact:true
}
];

}
