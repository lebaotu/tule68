'use strict';
const $=id=>document.getElementById(id), val=id=>$(id).value.trim(), keys=Object.keys(M1_TOPICS).sort();
const levels=['Cơ bản','Khá','Nâng cao'], states=['Sẵn sàng','Cần kiểm tra đáp án','Cần bổ sung hình'], letters=[...'ABCD'];
const esc=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const src=s=>(Object.prototype.hasOwnProperty.call(M1_IMAGES,s)?M1_IMAGES[s]:null)||(/^data:image\/(png|jpeg|webp);base64,[\w+/=]+$/.test(s)?s:'');
const pic=s=>src(s)?'<img alt="Hình minh họa" src="'+src(s)+'">':esc(s);
const options=q=>q.phan==='I'?'<div class="options '+(Object.values(q.phuongAn).some(s=>!src(s)&&s.length>14)?'long':'')+'">'+letters.map(k=>'<div><b>'+k+'.</b> '+pic(q.phuongAn[k])+'</div>').join('')+'</div>':'';
const fill=(id,list,all=false)=>$(id).innerHTML=(all?'<option value="">Tất cả</option>':'')+list.map(x=>'<option value="'+esc(x)+'">'+esc(keys.includes(x)?x+' · '+M1_TOPICS[x][0]:x)+'</option>').join('');
const kinds=k=>k?M1_TOPICS[k].slice(1):Object.values(M1_TOPICS).flatMap(a=>a.slice(1));
let bank=M1_BANK.slice(),exam,db,historyMap={},auto=true,limit=15,editing,photo,screen=0;
function pref(k,v){try{if(v===undefined)return localStorage.getItem('m1.'+k);localStorage.setItem('m1.'+k,v)}catch{}}
const media=matchMedia('(prefers-color-scheme: dark)');
const themeButtons=[...document.querySelectorAll('[data-theme-seg] button')];
let theme=['Tự động','Sáng','Tối'].includes(pref('theme'))?pref('theme'):'Tự động';
function paint(){
 document.documentElement.setAttribute('data-theme',theme==='Tối'||theme==='Tự động'&&media.matches?'dark':'light');
 for(const button of themeButtons)button.setAttribute('aria-pressed',button.textContent===theme);
}
for(const button of themeButtons)button.onclick=()=>{
 theme=button.textContent;pref('theme',theme);paint();
};
media.addListener(paint);paint();
// Số liệu và câu tôn sư trọng đạo trên màn chào.
$('stBank').textContent=M1_BANK.length;$('stReady').textContent=M1_BANK.filter(q=>q.trangThai===states[0]).length;$('stTopics').textContent=keys.length;
const quotes=[['Không thầy đố mày làm nên.','Tục ngữ'],['Tiên học lễ, hậu học văn.','Châm ngôn'],['Nhất tự vi sư, bán tự vi sư.','Châm ngôn'],['Kính thầy mới được làm thầy.','Tục ngữ'],['Uống nước nhớ nguồn.','Tục ngữ'],['Ăn quả nhớ kẻ trồng cây.','Tục ngữ'],['Một chữ cũng là thầy, nửa chữ cũng là thầy.','Tục ngữ'],['Cơm cha, áo mẹ, chữ thầy; gắng công mà học có ngày thành danh.','Ca dao'],['Có công mài sắt, có ngày nên kim.','Tục ngữ'],['Đi một ngày đàng, học một sàng khôn.','Tục ngữ'],['Muốn biết phải hỏi, muốn giỏi phải học.','Tục ngữ'],['Học thầy không tày học bạn.','Tục ngữ']];
let quoteAt=Math.floor(Math.random()*quotes.length);
function showQuote(){
 const box=$('wqBody'),[t,s]=quotes[quoteAt++%quotes.length];
 box.classList.add('fade');
 setTimeout(()=>{$('wqText').textContent=t;$('wqSrc').textContent=s;box.classList.remove('fade')},600);
}
$('wqText').textContent=quotes[quoteAt%quotes.length][0];$('wqSrc').textContent=quotes[quoteAt++%quotes.length][1];
const quoteTimer=setInterval(()=>{if($('welcome').hidden)clearInterval(quoteTimer);else showQuote()},15000);
function countdown(){
 const n=getPinLockRemainingSec();
 $('pin').disabled=$('access').querySelector('button').disabled=n>0;
 if(n){$('notice').textContent='Tạm khóa. Thử lại sau '+n+' giây.';setTimeout(countdown,1000)}
 else $('notice').textContent='';
}
countdown();
$('pin').oninput=()=>{$('pin').value=val('pin').replace(/\D/g,'').slice(0,8)};
$('access').onsubmit=async e=>{
 e.preventDefault();if(getPinLockRemainingSec())return;
 const digest=await sha256Hex(PIN_SALT+val('pin'));$('pin').value='';
 if(digest!==PIN_HASH){
  const n=getPinFails()+1;
  if(n>=PIN_MAX_FAILS){setPinFails(0);setPinLockUntil(Date.now()+PIN_LOCK_MS);countdown()}
  else{setPinFails(n);$('notice').textContent='Mã PIN không đúng ('+n+'/5 lần).'}
  return;
 }
 setPinFails(0);setPinLockUntil(0);setPinUnlocked(true);$('pinDialog').close();await start();applyGo();
};
$('lock').onclick=()=>location.reload();
// Màn chào: các nút mở hộp PIN; sau khi mở khóa mới vào app (và chạy thao tác của nút soạn nhanh).
let pendingGo=null;
function applyGo(){
 const g=pendingGo;pendingGo=null;if(!g||!isPinUnlocked())return;
 if(g.go==='bank'){tab(3);return}
 if(g.go==='quick'){
  $('mode').value=g.level==='Nâng cao'?'mixed':'bank';
  $('one').value=12;$('three').value=8;$('difficulty').value=g.level||'';refresh();
  $('create').click();return;
 }
 tab(0);
}
for(const b of document.querySelectorAll('[data-go]'))b.onclick=()=>{
 pendingGo={go:b.dataset.go,level:b.dataset.level};
 $('pin').value='';countdown();$('pinDialog').showModal();$('pin').focus();
};
$('pinClose').onclick=()=>$('pinDialog').close();
$('pinDialog').addEventListener('close',()=>{$('pin').value='';if(!isPinUnlocked())pendingGo=null});
function openStore(){
 return new Promise((ok,no)=>{
  const req=indexedDB.open('tht-m1',1);
  req.onupgradeneeded=()=>req.result.createObjectStore('kho');
  req.onerror=req.onblocked=no;req.onsuccess=()=>{db=req.result;ok()};
 });
}
function storage(data){
 return new Promise((ok,no)=>{
  const tx=db.transaction('kho',data?'readwrite':'readonly'),store=tx.objectStore('kho');
  const req=data?store.put(data,'cau') : store.get('cau');
  tx.oncomplete=()=>ok(req.result);tx.onabort=tx.onerror=no;
 });
}
async function save(next){
 try{await storage(next)}catch{alert('Không thể lưu trong trình duyệt. Hãy kiểm tra dung lượng hoặc quyền lưu dữ liệu.');return false}
 bank=next;refresh();list();return true;
}
async function start(){
 if(!isPinUnlocked())return;
 try{await openStore();bank=(await storage())||bank}
 catch{alert('Máy không cho phép dùng IndexedDB. Có thể soạn đề từ kho gốc nhưng không lưu được chỉnh sửa.')}
 historyMap=JSON.parse(pref('uses')||'{}');
 $('code').value=(pref('code')||'1').padStart(3,'0');$('year').value=pref('year')||'2026-2027';
 $('welcome').hidden=true;$('app').hidden=$('lock').hidden=false;
 refresh();
}
function tab(i){
 screen=i;
 document.querySelectorAll('nav button').forEach((b,j)=>b.classList.toggle('on',j===i));
 $('compose').hidden=i!==0;$('preview').hidden=i!==1&&i!==2;$('samples').hidden=i!==4;$('bank').hidden=i!==3;
 if(i===3)list();
 if(i===4&&!sampleQuestion)showSample();
 if(i===1||i===2){
  $('title').textContent=(i===1?'Đề thi':'Hướng dẫn chấm')+(exam?' · '+exam.code:'');
  $('tools').hidden=!exam;
  if(exam)renderPages(exam,i===2);
  else $('pages').textContent='Hãy tạo đề thi trước.';
 }
 scrollTo(0,0);
}
document.querySelectorAll('nav button').forEach((b,i)=>b.onclick=()=>tab(i));
for(const id of ['difficulty','level','grade'])fill(id,levels,id!=='grade');
fill('topic',keys,true);fill('category',keys);fill('type',kinds(),true);fill('status',states,true);fill('state',states);
$('topics').innerHTML=keys.map(k=>'<label><b>'+k+'</b><div>'+M1_TOPICS[k][0]+'<span id="cap'+k+'"></span></div><input id="qty'+k+'" min="0" type="number" value="0"></label>').join('');
function shuffle(arr){
 const a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a;
}
// Cùng bài xuất hiện ở hai nguồn. Giữ cả hai trong kho để đối chiếu.
const family=q=>({'M5-7':'M1-14','M6-III-8':'M2-19'})[q.id]||q.id;
function ready(){
 const seen=new Set(),texts=new Set();
 return bank.filter(q=>{
  if(val('focusTopic')&&val('focusTopic')!==q.chuyenDe)return false;
  if(q.trangThai!==states[0]||val('difficulty')&&q.mucDo!==val('difficulty')||seen.has(family(q)))return false;
  if(texts.has(q.deBai))return false;
  texts.add(q.deBai);seen.add(family(q));return true;
 });
}
const target=()=>[+val('one'),+val('three')];
const quota=()=>keys.map(k=>+val('qty'+k));
function total(){
 const n=quota().reduce((s,x)=>s+x,0);
 $('sum').textContent='Đã phân bổ '+n+' / '+(target()[0]+target()[1])+' câu';$('error').textContent='';
}
const uses=q=>historyMap[family(q)]||0;
function pools(){
 const a=shuffle(ready()).sort((a,b)=>uses(a)-uses(b));
 return keys.map(k=>['I','III'].map(p=>a.filter(q=>q.chuyenDe===k&&q.phan===p)));
}
// Xét lần lượt từng chuyên đề. Với mỗi cặp số câu đã phân bổ, giữ
// phương án có tổng số lần dùng thấp nhất, sau đó ưu tiên phân bổ đều.
function allocate(sets,counts){
 const [n,m]=target().map((x,i)=>Math.min(counts[i],Math.max(0,Math.floor(x))));
 const weight=(n+m)**2+1;
 const empty=keys.map(()=>0);
 // Giữ thời gian phản hồi ngắn khi nhập kho lớn và chọn hàng trăm câu.
 if((n+1)*(m+1)>12000){
  for(const [p,num] of [n,m].entries()){
   for(let j=0;j<num;j++){
    const i=shuffle(sets.map((_,i)=>i)).filter(i=>sets[i][p].length)
     .sort((a,b)=>uses(sets[a][p][0])-uses(sets[b][p][0])||empty[a]-empty[b])[0];
    empty[i]++;sets[i][p].shift();
   }
  }
  return empty;
 }
 let best=new Map([[0,{a:0,b:0,cost:0,used:empty}]]);
 for(const i of shuffle(sets.map((_,i)=>i))){
  const next=new Map();
  const costs=sets[i].map(pool=>{
   const sums=[0];
   for(const q of pool)sums.push(sums[sums.length-1]+uses(q));
   return sums;
  });
  for(const state of best.values()){
   for(let a=0;a<costs[0].length&&a+state.a<=n;a++){
    for(let b=0;b<costs[1].length&&b+state.b<=m;b++){
     const cost=state.cost+(costs[0][a]+costs[1][b])*weight+(a+b)**2;
     const key=(state.a+a)*(m+1)+state.b+b;
     if(next.has(key)&&next.get(key).cost<=cost)continue;
     const used=state.used.slice();used[i]=a+b;
     next.set(key,{a:state.a+a,b:state.b+b,cost,used});
    }
   }
  }
  best=next;
 }
 return best.get(n*(m+1)+m).used;
}
function refresh(){
 const generating=val('mode')!=='bank', focus=val('focusTopic');
 const sets=val('mode')==='generate'?keys.map(()=>[[],[]]):pools(),counts=[0,0];
 sets.forEach(([a,b],i)=>{
  counts[0]+=a.length;counts[1]+=b.length;
  const enabled=!focus||keys[i]===focus;
  $('qty'+keys[i]).disabled=!enabled;
  $('cap'+keys[i]).textContent=!enabled?'':val('mode')==='generate'?'Sinh cả hai phần':'Phần I: '+a.length+' · Phần III: '+b.length;
 });
 $('available').textContent='Sẵn sàng: '+counts[0]+' câu Phần I và '+counts[1]+' câu Phần III. Ưu tiên câu chưa dùng trên máy.';
 if(generating)$('available').textContent=val('mode')==='generate'?'Sinh câu mới theo mức độ và chuyên đề.':'Kho có '+counts[0]+' câu Phần I và '+counts[1]+' câu Phần III. Ưu tiên dùng kho cho một nửa đề, sinh thêm khi thiếu.';
 if(auto){
  const order=shuffle(keys.filter(k=>!focus||k===focus)),n=target().reduce((a,b)=>a+b);
  const used=generating?keys.map(k=>order.includes(k)?Math.floor(n/order.length)+Number(order.indexOf(k)<n%order.length):0):allocate(sets,counts);
  keys.forEach((k,i)=>$('qty'+k).value=used[i]);
 }
 total();
}
$('topics').oninput=()=>{auto=false;total()};
for(const id of ['one','three','difficulty'])$(id).oninput=refresh;
$('even').onclick=()=>{auto=true;refresh()};
fill('focusTopic',keys,true);
$('focusTopic').onchange=$('even').onclick;
$('mode').onchange=refresh;
function bankParts(n,m,nums,sets){
 if([n,m].some((x,p)=>x>sets.reduce((s,t)=>s+t[p].length,0)))throw Error('Không đủ câu sẵn sàng. Hãy giảm số câu hoặc chọn mức độ Tất cả.');

 // Mỗi chuyên đề có cận dưới và cận trên cho số câu phần I.
 const take=sets.map(([a,b],i)=>{
  if(nums[i]>a.length+b.length)throw Error('Chuyên đề '+keys[i]+' không đủ câu.');
  return Math.max(0,nums[i]-b.length);
 });
 let left=n-take.reduce((s,x)=>s+x,0);

 while(left>0){
  const candidates=sets.map(([a,b],i)=>({i,cost:take[i]<Math.min(nums[i],a.length)?uses(a[take[i]])-uses(b[nums[i]-take[i]-1]):Infinity})).sort((a,b)=>a.cost-b.cost);
  if(!isFinite(candidates[0].cost))break;
  take[candidates[0].i]++;left--;
 }
 if(left)throw Error('Phân bổ này không đủ câu từng phần. Hãy điều chỉnh hoặc chọn Tự phân bổ đều.');
 return [0,1].map(p=>shuffle(sets.flatMap((pair,i)=>pair[p].slice(0,p?nums[i]-take[i]:take[i]))));
}
function choose(){
 const [n,m]=target(),nums=quota();
 if(!val('code')||!val('year')||!$('minutes').checkValidity()||!val('minutes'))throw Error('Kiểm tra mã đề, năm học và thời gian.');
 if(![n,m,...nums].every(x=>Number.isInteger(x)&&x>=0)||!n&&!m)throw Error('Chọn số câu nguyên không âm và ít nhất một câu.');
 if(nums.reduce((s,x)=>s+x,0)!==n+m)throw Error('Tổng số câu theo chuyên đề chưa khớp với hai phần.');
 const sets=val('mode')==='generate'?keys.map(()=>[[],[]]):pools();
 const parts=val('mode')==='bank'?bankParts(n,m,nums,sets):generatedParts(n,m,nums,sets);
 const order=shuffle(letters),answers=shuffle(parts[0].map((_,i)=>order[i%4]));
 const longest=q=>!src(q.phuongAn[q.dapAn])&&letters.every(k=>k===q.dapAn||q.phuongAn[k].length<q.phuongAn[q.dapAn].length);
 if(val('mode')==='bank'&&n&&parts[0].every(longest)){
  const q=sets.flatMap(t=>t[0]).find(q=>!longest(q)&&parts[0].some(x=>x.chuyenDe===q.chuyenDe));
  if(!q)throw Error('Mọi đáp án đúng đều dài nhất. Hãy đổi phân bổ hoặc bổ sung câu hỏi.');
  parts[0][parts[0].findIndex(x=>x.chuyenDe===q.chuyenDe)]=q;
 }
 parts[0]=parts[0].map((q,i)=>{
  const a=answers[i],other=shuffle(letters.filter(k=>k!==q.dapAn));
  return {...q,dapAn:a,phuongAn:Object.fromEntries(letters.map(k=>[k,q.phuongAn[k===a?q.dapAn:other.pop()]]))};
 });
 return {parts,code:val('code'),year:val('year'),time:val('minutes')};
}
$('create').onclick=async()=>{
 $('create').disabled=true;
 try{
  const nextExam=choose(),storedIds=new Set(bank.map(q=>q.id));
  await Promise.all(nextExam.parts.flat().filter(q=>!storedIds.has(q.id)).map(prepareFigure));
  exam=nextExam;
  for(const q of exam.parts.flat())if(storedIds.has(q.id))historyMap[family(q)]=(historyMap[family(q)]||0)+1;
  pref('uses',JSON.stringify(historyMap));pref('year',exam.year);
  const next=/^\d+$/.test(exam.code)?Number(exam.code)+1:Number(pref('code')||1)+1;
  pref('code',next);$('code').value=String(next).padStart(3,'0');tab(1);refresh();
 }catch(e){$('error').textContent=e.message}finally{$('create').disabled=false}
};
function list(){
 const term=val('search').toLocaleLowerCase('vi');
 const a=bank.filter(q=>[['topic','chuyenDe'],['type','dangBai'],['level','mucDo'],['status','trangThai']].every(([id,k])=>!val(id)||q[k]===val(id))&&[q.id,q.deBai,q.nguon,q.dangBai,q.loiGiai,...Object.values(q.phuongAn)].join(' ').toLocaleLowerCase('vi').includes(term));
 $('count').textContent=a.length+' / '+bank.length+' câu hỏi';$('more').hidden=limit>=a.length;
 $('results').innerHTML=a.slice(0,limit).map(q=>'<article class="card"><div class="bar"><div class="meta">'+esc([q.id,'Phần '+q.phan,q.chuyenDe,q.dangBai,q.mucDo].join(' · '))+'</div><b class="'+(q.trangThai===states[0]?'meta':'warn')+'">'+q.trangThai+'</b></div><div class="q">'+esc(q.deBai)+'</div>'+pic(q.hinh)+options(q)+'<p><b>Đáp án: '+esc(q.dapAn||'Chưa xác định')+'</b> '+esc(q.loiGiai)+'</p><div class="bar"><span>'+esc(q.nguon)+'</span><div><button data-id="'+esc(q.id)+'">Sửa</button> <button class="del" data-id="'+esc(q.id)+'">Xóa</button></div></div></article>').join('');
}
$('filters').oninput=e=>{if(e.target.id==='topic')fill('type',kinds(val('topic')),true);limit=15;list()};
$('more').onclick=()=>{limit+=15;list()};
$('results').onclick=e=>{
 const q=bank.find(q=>q.id===e.target.dataset.id);if(!q)return;
 if(e.target.className==='del'){if(confirm('Xóa câu '+q.id+' trên máy này?'))save(bank.filter(x=>x!==q))}
 else edit(q);
};
$('category').onchange=()=>fill('kind',kinds(val('category')));
$('part').onchange=()=>{$('choices').hidden=val('part')!=='I';$('answer').placeholder=val('part')==='I'?'A, B, C hoặc D':'Kết quả'};
$('new').onclick=()=>edit();
$('close').onclick=()=>$('dialog').close();
function showPhoto(s){photo=s;$('sample').hidden=$('clear').hidden=!s;if(s)$('sample').src=src(s)}
function edit(q){
 editing=q;$('edit').reset();$('editTitle').textContent=q?'Sửa câu '+q.id:'Thêm câu hỏi';$('warning').textContent='';
 if(q)$('category').value=q.chuyenDe;$('category').onchange();
 if(q)for(const [id,key] of Object.entries({part:'phan',grade:'mucDo',kind:'dangBai',question:'deBai',answer:'dapAn',solution:'loiGiai',source:'nguon',state:'trangThai'}))$(id).value=q[key];
 $('choices').innerHTML=letters.map(k=>{
  const v=q?.phuongAn[k]||'';
  return '<label>'+k+(src(v)?pic(v):'')+'<input id="opt'+k+'" value="'+esc(src(v)?'':v)+'" placeholder="'+(src(v)?'Để trống để giữ hình':'Phương án '+k)+'"></label>';
 }).join('');
 $('part').onchange();showPhoto(q?.hinh||'');$('dialog').showModal();
}
$('clear').onclick=()=>{showPhoto('');$('upload').value=''};
$('upload').onchange=async()=>{
 const file=$('upload').files[0];if(!file)return;
 const im=new Image(),url=URL.createObjectURL(file);im.src=url;
 try{await im.decode();const c=document.createElement('canvas'),s=Math.min(1,1800/Math.max(im.width,im.height));
 c.width=im.width*s;c.height=im.height*s;c.getContext('2d').drawImage(im,0,0,c.width,c.height);showPhoto(c.toDataURL())}
 catch{$('warning').textContent='Không đọc được ảnh.'}finally{URL.revokeObjectURL(url)}
};
function valid(q){
 const ok=s=>typeof s==='string';
 return q&&ok(q.id)&&q.id&&keys.includes(q.chuyenDe)&&kinds(q.chuyenDe).includes(q.dangBai)&&states.includes(q.trangThai)&&levels.includes(q.mucDo)&&[q.deBai,q.loiGiai,q.dapAn,q.nguon,q.hinh].every(ok)&&q.deBai.trim()&&(!q.hinh||src(q.hinh))&&q.phuongAn&&(q.phan==='III'||q.phan==='I'&&letters.every(k=>ok(q.phuongAn[k])&&q.phuongAn[k].trim())&&new Set(letters.map(k=>q.phuongAn[k])).size===4)&&
 (q.trangThai!==states[0]||(q.phan==='I'?letters.includes(q.dapAn):q.dapAn.trim()));
}
$('edit').onsubmit=async e=>{
 e.preventDefault();
 const q={id:editing?.id||'M1T-'+Date.now(),phan:val('part'),chuyenDe:val('category'),dangBai:val('kind'),mucDo:val('grade'),deBai:val('question'),nguon:val('source')||'Tự soạn',loiGiai:val('solution'),dapAn:val('answer'),trangThai:val('state'),hinh:photo,phuongAn:{}};
 if(q.phan==='I'){q.dapAn=q.dapAn.toUpperCase();for(const k of letters){const v=editing?.phuongAn[k];q.phuongAn[k]=val('opt'+k)||(src(v)?v:'')}}
 if(!q.dapAn&&q.trangThai===states[0])q.trangThai=states[1];
 if(!valid(q)){$('warning').textContent='Kiểm tra đề bài, bốn phương án khác nhau và đáp án.';return}
 if(await save(editing?bank.map(x=>x===editing?q:x):[q,...bank]))$('dialog').close();
};
$('export').onclick=()=>download(new Blob([JSON.stringify(bank.map(q=>({...q,hinh:src(q.hinh),phuongAn:Object.fromEntries(Object.entries(q.phuongAn).map(([k,v])=>[k,src(v)||v]))})))],{type:'application/json'}),'Kho-M1.json');
$('import').onclick=()=>$('file').click();
$('file').onchange=async()=>{
 try{
  const a=JSON.parse(await $('file').files[0].text());
  if(!Array.isArray(a)||!a.every(valid)||new Set(a.map(q=>q.id)).size!==a.length)throw Error();
  if(confirm('Thay kho hiện tại bằng '+a.length+' câu trong tệp? Nếu cần giữ kho cũ, hãy hủy và xuất kho trước.'))await save(a);
 }catch{alert('Tệp kho không hợp lệ. Dữ liệu hiện tại được giữ nguyên.')}
 $('file').value='';
};

// Chỉ lưu PNG trong kho để cả bản in và Word dùng được hình SVG ngoại tuyến.
async function prepareFigure(q){
 if(!q.figure)return;
 const im=new Image();
 im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(q.figure);
 await im.decode();
 const canvas=document.createElement('canvas');
 canvas.width=im.naturalWidth*2;canvas.height=im.naturalHeight*2;
 canvas.getContext('2d').drawImage(im,0,0,canvas.width,canvas.height);
 q.hinh=canvas.toDataURL();
 delete q.figure;
}
const templateIds=k=>M1_GENERATORS.templates.flatMap((t,i)=>t.topic===k?[i]:[]);
const seed=()=>crypto.getRandomValues(new Uint32Array(1))[0];
function generatedParts(n,m,nums,sets){
 const left=[n,m],parts=[[],[]],seen=new Set(),remaining=nums.slice();
 // Dành chỗ cho câu mới ở cả hai phần, không buộc mỗi chuyên đề phải có câu kho.
 for(const p of shuffle([0,1])){
  const wanted=Math.floor(left[p]/2);
  const pool=shuffle(sets.flatMap(pair=>pair[p])).sort((a,b)=>uses(a)-uses(b));
  for(const q of pool){
   if(parts[p].length===wanted)break;
   const i=keys.indexOf(q.chuyenDe);
   if(!remaining[i]||seen.has(M1_GENERATORS.identity(q)))continue;
   parts[p].push(q);seen.add(M1_GENERATORS.identity(q));remaining[i]--;left[p]--;
  }
 }

 remaining.forEach((size,i)=>{
  const ids=shuffle(templateIds(keys[i]));
  for(let j=0;j<size;j++){
   const p=Math.random()*(left[0]+left[1])<left[0]?0:1;
   left[p]--;
   const level=val('difficulty')||shuffle(levels)[0];
   let q;
   for(let attempt=0;attempt<120;attempt++){
    q=M1_GENERATORS.generate(ids[(j+Math.floor(attempt/10))%ids.length],seed(),level,p?'III':'I');
    if(!seen.has(M1_GENERATORS.identity(q)))break;
   }
   if(seen.has(M1_GENERATORS.identity(q)))throw Error('Không còn đủ câu khác nhau. Hãy giảm số câu ở chuyên đề '+keys[i]+'.');
   seen.add(M1_GENERATORS.identity(q));parts[p].push(q);
  }
 });
 return parts.map(shuffle);
}

let sampleQuestion,sampleVersion=0;
fill('sampleTopic',keys);fill('sampleLevel',levels);
function updateTemplates(){
 $('template').replaceChildren(...templateIds(val('sampleTopic')).map(i=>new Option(M1_GENERATORS.templates[i].title,i)));
}
updateTemplates();
async function showSample(){
 const version=++sampleVersion;
 $('keep').disabled=true;$('sampleStatus').textContent='Đang sinh câu…';
 try{
  const q=M1_GENERATORS.generate(+val('template'),seed(),val('sampleLevel'),val('samplePart'));
  await prepareFigure(q);
  if(version!==sampleVersion)return;
  sampleQuestion=q;
  $('sampleText').textContent=q.deBai;
  $('sampleContent').innerHTML=(q.hinh?'<img class="art" src="'+src(q.hinh)+'" alt="Hình minh họa">':'')+options(q);
  $('sampleSolution').textContent='Đáp án: '+q.dapAn+'. '+q.loiGiai;
  $('sampleStatus').textContent=q.dangBai;
  $('keep').disabled=false;
 }catch{if(version===sampleVersion)$('sampleStatus').textContent='Không tạo được câu. Hãy thử lại.'}
}
$('sampleTopic').onchange=()=>{updateTemplates();showSample()};
for(const id of ['template','sampleLevel','samplePart'])$(id).onchange=showSample;
$('reroll').onclick=showSample;
$('keep').onclick=async()=>{
 const q=sampleQuestion;
 $('keep').disabled=true;
 if(bank.some(x=>x.id===q.id||x.deBai===q.deBai)){
  $('sampleStatus').textContent='Câu này đã có trong kho.';return;
 }
 const ok=await save([q,...bank]);
 if(q===sampleQuestion){
  $('sampleStatus').textContent=ok?'Đã lưu vào kho trên máy này.':'Chưa lưu được câu.';
  $('keep').disabled=ok;
 }
};
