'use strict';
const $=id=>document.getElementById(id), val=id=>$(id).value.trim(), keys=Object.keys(M1_TOPICS).sort();
const levels=['Cơ bản','Khá','Nâng cao'], states=['Sẵn sàng','Cần kiểm tra đáp án','Cần bổ sung hình'], letters=[...'ABCD'];
const esc=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const src=s=>(Object.prototype.hasOwnProperty.call(M1_IMAGES,s)?M1_IMAGES[s]:null)||(/^data:image\/(png|jpeg|webp);base64,[\w+/=]+$/.test(s)?s:'');
const pic=s=>src(s)?'<img alt="'+t('Hình minh họa')+'" src="'+src(s)+'">':esc(s);
const options=q=>q.phan==='I'?'<div class="options '+(Object.values(q.phuongAn).some(s=>!src(s)&&s.length>14)?'long':'')+'">'+letters.map(k=>'<div><b>'+k+'.</b> '+pic(q.phuongAn[k])+'</div>').join('')+'</div>':'';
function optionLabel(value){
 return keys.includes(value)?value+' · '+t(M1_TOPICS[value][0]):t(value||'Tất cả');
}
function fill(id,list,all=false){
 const values=all?['',...list]:list;
 $(id).replaceChildren(...values.map(value=>new Option(optionLabel(value),value)));
 $(id).dataset.translateOptions='';
}
const kinds=k=>k?M1_TOPICS[k].slice(1):Object.values(M1_TOPICS).flatMap(a=>a.slice(1));
let bank=M1_BANK.slice(),exam,db,historyMap={},auto=true,limit=15,editing,photo,screen=0;
const media=matchMedia('(prefers-color-scheme: dark)');
const themeButtons=document.querySelectorAll('.theme');
const languageButtons=document.querySelectorAll('.language');
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
const themes=['Tự động','Sáng','Tối'];
let theme=themes.includes(pref('theme'))?pref('theme'):themes[0];
const themeIcons=[
 '<circle cx="12" cy="12" r="9"/><path fill="currentColor" d="M12 3a9 9 0 0 0 0 18Z"/>',
 '<circle cx="12" cy="12" r="4"/><path d="M12 2v3m0 14v3M2 12h3m14 0h3M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2"/>',
 '<path transform="translate(-3.8 3.8)" d="M21 13A9 9 0 0 1 11 3a8 8 0 0 0 10 10Z"/>'
];
function labelButton(button,label){
 button.title=label;
 button.setAttribute('aria-label',label);
}
function paint(active){
 const i=themes.indexOf(theme);
 document.documentElement.dataset.theme=i===2||i===0&&media.matches?'dark':'light';
 for(const button of themeButtons){
  labelButton(button,t('Giao diện: {0}. Bấm để chuyển sang {1}',t(theme),t(themes[(i+1)%3])));
  const old=button.lastElementChild;
  button.innerHTML='<svg class="ic" aria-hidden="true" viewBox="0 0 24 24">'+themeIcons[i]+'</svg>';
  if(active!==button||reduced.matches||!old||!old.animate)continue;
  const icon=button.firstElementChild;
  button.prepend(old);
  const timing={duration:350,easing:'ease-out'};
  old.animate([{opacity:1,transform:'none'},{opacity:0,transform:'translateX(-24px)'}],{...timing,fill:'forwards'}).onfinish=()=>old.remove();
  const turn=['rotateY(180deg)','rotate(-90deg)','rotate(-30deg)'][i];
  const frames=[{opacity:0,transform:'translateX(24px) '+turn}];
  if(i===2)frames.push({opacity:1,transform:'rotate(16deg)',offset:.65});
  frames.push({opacity:1,transform:'none'});
  icon.animate(frames,timing);
  if(i===1)icon.querySelector('path').animate({transform:['scale(1)','scale(1.15)','scale(1)']},timing);
 }
}
for(const button of themeButtons)button.onclick=()=>{
 theme=themes[(themes.indexOf(theme)+1)%3];pref('theme',theme);paint(button);
};
media.addListener(()=>paint());
$('stBank').textContent=M1_BANK.length;$('stReady').textContent=M1_BANK.filter(q=>q.trangThai===states[0]).length;$('stTopics').textContent=keys.length;
let quoteAt=Math.floor(Math.random()*quotes.length);
function showQuote(){
 const [text,source]=quotes[quoteAt];
 $('wqText').textContent=t(text);
 $('wqSrc').textContent=t(source);
}
const quoteTimer=setInterval(()=>{
 if($('welcome').hidden)return clearInterval(quoteTimer);
 const box=$('wqBody');
 box.classList.add('fade');
 setTimeout(()=>{quoteAt=(quoteAt+1)%quotes.length;showQuote();box.classList.remove('fade')},reduced.matches?0:600);
},15000);
function localizeHeader(){
 localizeStatic();paint();showQuote();
 for(const button of languageButtons){
  button.textContent=language.toUpperCase();
  labelButton(button,t('Tiếng Việt. Bấm để chuyển sang tiếng Anh'));
 }
}
localizeHeader();
function countdown(){
 const n=getPinLockRemainingSec();
 $('pin').disabled=$('access').querySelector('button').disabled=n>0;
 if(n){$('notice').textContent=t('Tạm khóa. Thử lại sau {0} giây.',n);setTimeout(countdown,1000)}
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
  else{setPinFails(n);$('notice').textContent=t('Mã PIN không đúng ({0}/5 lần).',n)}
  return;
 }
 setPinFails(0);setPinLockUntil(0);setPinUnlocked(true);$('pinDialog').close();await start();applyGo();
};
$('lock').onclick=async()=>{
 const shackle=$('lock').querySelector('path');
 setPinUnlocked(false);
 $('app').inert=true;
 if(!reduced.matches&&shackle.animate){
  await shackle.animate({transform:['translateY(-4px)','translateY(0)']},250).finished.catch(()=>{});
 }
 location.reload();
};
// Màn chào: các nút mở hộp PIN; sau khi mở khóa mới vào app (và chạy thao tác của nút soạn nhanh).
let pendingGo=null;
function applyGo(){
 const g=pendingGo;pendingGo=null;if(!g||!isPinUnlocked())return;
 if(g.go==='bank'){tab(3);return}
 if(g.go==='compose'&&exam){tab(pref('lastExamScreen')==='2'?2:1);return}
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
  const req=indexedDB.open('tht-m1',2);
  req.onupgradeneeded=()=>{
   const schema=req.result;
   if(!schema.objectStoreNames.contains('kho'))schema.createObjectStore('kho');
   if(!schema.objectStoreNames.contains('de'))schema.createObjectStore('de',{keyPath:'key'});
   if(!schema.objectStoreNames.contains('lichSuDe'))schema.createObjectStore('lichSuDe',{keyPath:'key'});
  };
  req.onerror=req.onblocked=no;req.onsuccess=()=>{db=req.result;db.onversionchange=()=>{db.close();db=null};ok()};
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
 try{await storage(next)}catch{alert(t('Không thể lưu trong trình duyệt. Hãy kiểm tra dung lượng hoặc quyền lưu dữ liệu.'));return false}
 bank=next;refresh();list();return true;
}
async function start(){
 if(!isPinUnlocked())return;
 try{await openStore();bank=(await storage())||bank}
 catch{alert(t('Máy không cho phép dùng IndexedDB. Có thể soạn đề từ kho gốc nhưng không lưu được chỉnh sửa.'))}
 try{historyMap=JSON.parse(pref('uses')||'{}')||{}}catch{historyMap={}}
 try{const last=JSON.parse(pref('lastExam')||'null');if(last&&db)exam=await examStore.get(db,last)}catch{}
 $('code').value=(pref('code')||'1').padStart(3,'0');$('year').value=pref('year')||'2026-2027';
 $('welcome').hidden=true;$('app').hidden=$('lock').hidden=false;
 refresh();
}
function previewLabels(){
 $('zoom').textContent=t($('zoom').getAttribute('aria-pressed')==='true'?'Thu nhỏ':'Phóng to');
 $('title').textContent=t(screen===1?'Đề thi':'Hướng dẫn chấm')+(exam?' · '+exam.code:'');
 if(!exam)$('pages').textContent=t('Hãy tạo đề thi trước.');
 else if($('pages').dataset.message)$('pages').textContent=t($('pages').dataset.message);
}
function tab(i){
 if(typeof resetPdf==='function')resetPdf();
 screen=i;
 document.querySelectorAll('nav button').forEach((b,j)=>b.classList.toggle('on',j===i));
 $('examHistory').hidden=i!==5;
 if(i===5)loadExamHistory();
 $('compose').hidden=i!==0;$('preview').hidden=i!==1&&i!==2;$('samples').hidden=i!==4;$('bank').hidden=i!==3;
 if(i===3)list();
 if(i===4&&!sampleQuestion)showSample();
 if(i===1||i===2){
  previewLabels();
  $('tools').hidden=!exam;
  if(exam){pref('lastExam',JSON.stringify(exam.key));pref('lastExamScreen',i);renderPages(exam,i===2)}
 }
 scrollTo(0,0);
}
document.querySelectorAll('nav button').forEach((b,i)=>b.onclick=()=>tab(i));
for(const id of ['difficulty','level','grade'])fill(id,levels,id!=='grade');
fill('topic',keys,true);fill('category',keys);fill('type',kinds(),true);fill('status',states,true);fill('state',states);
$('topics').innerHTML=keys.map(k=>'<label><b>'+k+'</b><div><strong class="topic-name">'+t(M1_TOPICS[k][0])+'</strong><span id="cap'+k+'"></span></div><input id="qty'+k+'" min="0" type="number" value="0"></label>').join('');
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
let examError;
function examFailure(...message){
 return Object.assign(new Error(t(...message)),{messageKey:message});
}
function total(clear=true){
 const n=quota().reduce((s,x)=>s+x,0);
 $('sum').textContent=t('Đã phân bổ {0} / {1} câu',n,target()[0]+target()[1]);if(clear){examError=null;$('error').textContent=''}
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
function refresh(reallocate=true){
 const generating=val('mode')!=='bank', focus=val('focusTopic');
 const sets=val('mode')==='generate'?keys.map(()=>[[],[]]):pools(),counts=[0,0];
 sets.forEach(([a,b],i)=>{
  counts[0]+=a.length;counts[1]+=b.length;
  const enabled=!focus||keys[i]===focus;
  $('qty'+keys[i]).disabled=!enabled;
  $('cap'+keys[i]).textContent=!enabled?'':val('mode')==='generate'?t('Sinh cả hai phần'):t('Phần I: {0} · Phần II: {1}',a.length,b.length);
 });
 $('available').textContent=t('Sẵn sàng: {0} câu Phần I và {1} câu Phần II. Ưu tiên câu chưa dùng trên máy.',...counts);
 if(generating)$('available').textContent=val('mode')==='generate'?t('Sinh câu mới theo mức độ và chuyên đề.'):t('Kho có {0} câu Phần I và {1} câu Phần II. Ưu tiên dùng kho cho một nửa đề, sinh thêm khi thiếu.',...counts);
 if(auto&&reallocate){
  const order=shuffle(keys.filter(k=>!focus||k===focus)),n=target().reduce((a,b)=>a+b);
  const used=generating?keys.map(k=>order.includes(k)?Math.floor(n/order.length)+Number(order.indexOf(k)<n%order.length):0):allocate(sets,counts);
  keys.forEach((k,i)=>$('qty'+k).value=used[i]);
 }
 total(reallocate);
}
$('topics').oninput=()=>{auto=false;total()};
for(const id of ['one','three','difficulty'])$(id).oninput=()=>refresh();
$('even').onclick=()=>{auto=true;refresh()};
fill('focusTopic',keys,true);
$('focusTopic').onchange=$('even').onclick;
$('mode').onchange=()=>refresh();
function bankParts(n,m,nums,sets){
 if([n,m].some((x,p)=>x>sets.reduce((s,t)=>s+t[p].length,0)))throw examFailure('Không đủ câu sẵn sàng. Hãy giảm số câu hoặc chọn mức độ Tất cả.');

 // Mỗi chuyên đề có cận dưới và cận trên cho số câu phần I.
 const take=sets.map(([a,b],i)=>{
  if(nums[i]>a.length+b.length)throw examFailure('Chuyên đề {0} không đủ câu.',keys[i]);
  return Math.max(0,nums[i]-b.length);
 });
 let left=n-take.reduce((s,x)=>s+x,0);

 while(left>0){
  const candidates=sets.map(([a,b],i)=>({i,cost:take[i]<Math.min(nums[i],a.length)?uses(a[take[i]])-uses(b[nums[i]-take[i]-1]):Infinity})).sort((a,b)=>a.cost-b.cost);
  if(!isFinite(candidates[0].cost))break;
  take[candidates[0].i]++;left--;
 }
 if(left)throw examFailure('Phân bổ này không đủ câu từng phần. Hãy điều chỉnh hoặc chọn Tự phân bổ đều.');
 return [0,1].map(p=>shuffle(sets.flatMap((pair,i)=>pair[p].slice(0,p?nums[i]-take[i]:take[i]))));
}
function choose(){
 const [n,m]=target(),nums=quota();
 if(!val('code')||!val('year')||!$('minutes').checkValidity()||!val('minutes'))throw examFailure('Kiểm tra mã đề, năm học và thời gian.');
 if(![n,m,...nums].every(x=>Number.isInteger(x)&&x>=0)||!n&&!m)throw examFailure('Chọn số câu nguyên không âm và ít nhất một câu.');
 if(nums.reduce((s,x)=>s+x,0)!==n+m)throw examFailure('Tổng số câu theo chuyên đề chưa khớp với hai phần.');
 const sets=val('mode')==='generate'?keys.map(()=>[[],[]]):pools();
 const parts=val('mode')==='bank'?bankParts(n,m,nums,sets):generatedParts(n,m,nums,sets);
 const order=shuffle(letters),answers=shuffle(parts[0].map((_,i)=>order[i%4]));
 const longest=q=>!src(q.phuongAn[q.dapAn])&&letters.every(k=>k===q.dapAn||q.phuongAn[k].length<q.phuongAn[q.dapAn].length);
 if(val('mode')==='bank'&&n&&parts[0].every(longest)){
  const q=sets.flatMap(t=>t[0]).find(q=>!longest(q)&&parts[0].some(x=>x.chuyenDe===q.chuyenDe));
  if(!q)throw examFailure('Mọi đáp án đúng đều dài nhất. Hãy đổi phân bổ hoặc bổ sung câu hỏi.');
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
  $('duplicateExam').hidden=true;
  const key=examKey(val('year'),val('code'));
  if(await examStore.get(db,key)){duplicateExam(key);return}
  const nextExam={...choose(),key,createdAt:Date.now()},storedIds=new Set(bank.map(q=>q.id));
  await Promise.all(nextExam.parts.flat().filter(q=>!storedIds.has(q.id)).map(prepareFigure));
  nextExam.parts=nextExam.parts.map(part=>part.map(q=>({...q,hinh:src(q.hinh)||q.hinh,
   phuongAn:Object.fromEntries(Object.entries(q.phuongAn).map(([k,v])=>[k,src(v)||v]))})));
  try{await examStore.add(db,nextExam)}catch(err){
   if(await examStore.get(db,key).catch(()=>null)){duplicateExam(key);return}
   throw err;
  }
  exam=nextExam;
  for(const q of exam.parts.flat())if(storedIds.has(q.id))historyMap[family(q)]=(historyMap[family(q)]||0)+1;
  pref('uses',JSON.stringify(historyMap));pref('year',exam.year);
  const next=/^\d+$/.test(exam.code)?Number(exam.code)+1:Number(pref('code')||1)+1;
  pref('code',next);$('code').value=String(next).padStart(3,'0');tab(1);refresh();
 }catch(e){examError=e.messageKey||['Không lưu được đề trên máy này. Đề chưa được tạo; hãy kiểm tra dung lượng hoặc thử lại.'];$('error').textContent=t(...examError)}finally{$('create').disabled=false}
};
function duplicateExam(key){
 $('error').textContent='';
 $('duplicateExam').hidden=false;
 $('openDuplicate').onclick=()=>openArchived(key,1);
 $('openDuplicate').focus();
}
for(const id of ['year','code'])$(id).addEventListener('input',()=>{$('duplicateExam').hidden=true});
let examRows=[],pendingDelete=null;
const historyDate=ts=>new Intl.DateTimeFormat(language==='en'?'en-GB':'vi-VN',{dateStyle:'short',timeStyle:'short'}).format(ts);
function historyButton(label,action,kind){
 const b=document.createElement('button');b.type='button';b.textContent=t(label);
 if(kind)b.className=kind;b.onclick=action;return b;
}
function renderExamHistory(){
 const query=val('historySearch').toUpperCase();
 const rows=examRows.filter(row=>row.code.toUpperCase().includes(query)||row.year.toUpperCase().includes(query));
 $('historyList').replaceChildren();
 $('clearHistory').disabled=!examRows.length;
 $('historyStatus').textContent=examRows.length?(rows.length?t('{0} đề đã lưu',rows.length):t('Không tìm thấy đề phù hợp.')):t('Chưa có đề nào được lưu.');
 for(const row of rows){
  const item=document.createElement('article'),info=document.createElement('div'),name=document.createElement('strong'),detail=document.createElement('small'),actions=document.createElement('div');
  item.className='history-item';actions.className='row';
  name.textContent=t('Mã đề {0}',row.code);
  detail.textContent=t('{0} · {1} · {2} trắc nghiệm + {3} trả lời ngắn',row.year,historyDate(row.createdAt),...row.counts);
  info.append(name,detail);
  actions.append(historyButton('Mở đề',()=>openArchived(row.key,1)),historyButton('Hướng dẫn chấm',()=>openArchived(row.key,2)),historyButton('Xóa đề',()=>confirmHistoryDelete(row),'danger'));
  item.append(info,actions);$('historyList').append(item);
 }
}
let historyLoad=0;
async function loadExamHistory(){
 const version=++historyLoad;
 try{const rows=await examStore.list(db);if(version!==historyLoad)return;examRows=rows.sort((a,b)=>b.createdAt-a.createdAt);renderExamHistory()}
 catch{if(version!==historyLoad)return;examRows=[];renderExamHistory();$('historyStatus').textContent=t('Không đọc được lịch sử trên trình duyệt này.')}
}
async function openArchived(key,view){
 try{
  const saved=await examStore.get(db,key);
  if(!saved){tab(5);return}
  exam=saved;tab(view);
 }catch{alert(t('Không đọc được lịch sử trên trình duyệt này.'))}
}
function confirmHistoryDelete(row){
 pendingDelete=row?row.key:'all';
 const dialog=$('historyConfirm');
 $('historyConfirmText').textContent=row?t('Xóa đề {0} ({1}) và hướng dẫn chấm trên trình duyệt này? Sau đó có thể dùng lại mã đề.',row.code,row.year):t('Xóa tất cả đề và hướng dẫn chấm đã lưu trên trình duyệt này? Các tệp đã tải không bị xóa.');
 dialog.returnValue='cancel';dialog.showModal();
}
$('historyConfirm').addEventListener('close',async()=>{
 const key=pendingDelete;pendingDelete=null;
 if(!key||$('historyConfirm').returnValue!=='delete')return;
 try{
  if(key==='all')await examStore.clear(db);else await examStore.remove(db,key);
  if(key==='all'||exam&&JSON.stringify(exam.key)===JSON.stringify(key)){exam=undefined;pref('lastExam','null')}
  await loadExamHistory();$('historyStatus').textContent=t('Đã xóa lịch sử đã chọn.');
 }catch{alert(t('Không xóa được lịch sử.'))}
});
$('historySearch').oninput=renderExamHistory;
$('clearHistory').onclick=()=>confirmHistoryDelete();
$('resetCode').onclick=()=>{pref('code',1);$('code').value='001';$('duplicateExam').hidden=true;$('historyStatus').textContent=t('Đã đặt số thứ tự về 001. Lịch sử không thay đổi.')};
// Giữ mã cũ khi lưu, tra ảnh và đối chiếu lịch sử.
const displayId=id=>id.replace(/-III(?=-|$)/g,'-II');
const sourceText=s=>s.replace(/(phần )III\b/gi,'$1II');
function sourceLabel(s){
 const text=sourceText(s);
 const prefix='Sinh tự động · ';
 if(text.startsWith(prefix))return t('Sinh tự động')+' · '+t(text.slice(prefix.length));
 if(text==='Tự soạn')return t(text);
 return text.replace(/( · |, | - |\()(phần|câu|trang|ví dụ|Câu|Đợt|Bán kết|Chung kết|Sơ loại|Sơ khảo|Tự do|Vòng loại|bản đầy đủ)(?=[ ,])/g,
  (_,sep,key)=>sep+t(key));
}
function list(){
 const term=val('search').toLocaleLowerCase('vi');
 const a=bank.filter(q=>[['topic','chuyenDe'],['type','dangBai'],['level','mucDo'],['status','trangThai']].every(([id,k])=>!val(id)||q[k]===val(id))&&[q.id,displayId(q.id),q.deBai,q.nguon,sourceLabel(q.nguon),t(q.dangBai),q.dangBai,q.loiGiai,...Object.values(q.phuongAn)].join(' ').toLocaleLowerCase('vi').includes(term));
 $('count').textContent=t('{0} / {1} câu hỏi',a.length,bank.length);$('more').hidden=limit>=a.length;
 $('results').innerHTML=a.slice(0,limit).map(q=>'<article class="card"><div class="bar"><div class="meta">'+esc([displayId(q.id),t('Phần')+' '+(q.phan==='I'?'I':'II'),q.chuyenDe,t(q.dangBai),t(q.mucDo)].join(' · '))+'</div><b class="'+(q.trangThai===states[0]?'meta':'warn')+'">'+t(q.trangThai)+'</b></div><div class="q">'+esc(q.deBai)+'</div>'+pic(q.hinh)+options(q)+'<p><b>'+t('Đáp án:')+' '+esc(q.dapAn||t('Chưa xác định'))+'</b> '+esc(q.loiGiai)+'</p><div class="bar"><span>'+esc(sourceLabel(q.nguon))+'</span><div><button data-id="'+esc(q.id)+'">'+t('Sửa')+'</button> <button class="del" data-id="'+esc(q.id)+'">'+t('Xóa')+'</button></div></div></article>').join('');
}
$('filters').oninput=e=>{if(e.target.id==='topic')fill('type',kinds(val('topic')),true);limit=15;list()};
$('more').onclick=()=>{limit+=15;list()};
$('results').onclick=e=>{
 const q=bank.find(q=>q.id===e.target.dataset.id);if(!q)return;
 if(e.target.className==='del'){if(confirm(t('Xóa câu {0} trên máy này?',displayId(q.id))))save(bank.filter(x=>x!==q))}
 else edit(q);
};
$('category').onchange=()=>fill('kind',kinds(val('category')));
$('part').onchange=()=>{$('choices').hidden=val('part')!=='I';$('answer').placeholder=val('part')==='I'?t('A, B, C hoặc D'):t('Kết quả')};
$('new').onclick=()=>edit();
$('close').onclick=()=>$('dialog').close();
function showPhoto(s){photo=s;$('sample').hidden=$('clear').hidden=!s;if(s)$('sample').src=src(s)}
function edit(q){
 editing=q;$('edit').reset();$('editTitle').textContent=q?t('Sửa câu {0}',displayId(q.id)):t('Thêm câu hỏi');$('warning').textContent='';
 if(q)$('category').value=q.chuyenDe;$('category').onchange();
 if(q)for(const [id,key] of Object.entries({part:'phan',grade:'mucDo',kind:'dangBai',question:'deBai',answer:'dapAn',solution:'loiGiai',source:'nguon',state:'trangThai'}))$(id).value=key==='nguon'?sourceText(q[key]):q[key];
 $('choices').innerHTML=letters.map(k=>{
  const v=q?.phuongAn[k]||'';
  return '<label>'+k+(src(v)?pic(v):'')+'<input id="opt'+k+'" value="'+esc(src(v)?'':v)+'" placeholder="'+(src(v)?t('Để trống để giữ hình'):t('Phương án {0}',k))+'"></label>';
 }).join('');
 $('part').onchange();showPhoto(q?.hinh||'');$('dialog').showModal();
}
$('clear').onclick=()=>{showPhoto('');$('upload').value=''};
$('pickImage').onclick=()=>$('upload').click();
$('upload').onchange=async()=>{
 const file=$('upload').files[0];if(!file)return;
 const im=new Image(),url=URL.createObjectURL(file);im.src=url;
 try{await im.decode();const c=document.createElement('canvas'),s=Math.min(1,1800/Math.max(im.width,im.height));
 c.width=im.width*s;c.height=im.height*s;c.getContext('2d').drawImage(im,0,0,c.width,c.height);showPhoto(c.toDataURL())}
 catch{$('warning').textContent=t('Không đọc được ảnh.')}finally{URL.revokeObjectURL(url)}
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
 if(!valid(q)){$('warning').textContent=t('Kiểm tra đề bài, bốn phương án khác nhau và đáp án.');return}
 if(await save(editing?bank.map(x=>x===editing?q:x):[q,...bank]))$('dialog').close();
};
$('export').onclick=()=>download(new Blob([JSON.stringify(bank.map(q=>({...q,hinh:src(q.hinh),phuongAn:Object.fromEntries(Object.entries(q.phuongAn).map(([k,v])=>[k,src(v)||v]))})))],{type:'application/json'}),'Kho-M1.json');
$('import').onclick=()=>$('file').click();
$('file').onchange=async()=>{
 try{
  const a=JSON.parse(await $('file').files[0].text());
  if(!Array.isArray(a)||!a.every(valid)||new Set(a.map(q=>q.id)).size!==a.length)throw Error();
  if(confirm(t('Thay kho hiện tại bằng {0} câu trong tệp? Nếu cần giữ kho cũ, hãy hủy và xuất kho trước.',a.length)))await save(a);
 }catch{alert(t('Tệp kho không hợp lệ. Dữ liệu hiện tại được giữ nguyên.'))}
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
   if(seen.has(M1_GENERATORS.identity(q)))throw examFailure('Không còn đủ câu khác nhau. Hãy giảm số câu ở chuyên đề {0}.',keys[i]);
   seen.add(M1_GENERATORS.identity(q));parts[p].push(q);
  }
 });
 return parts.map(shuffle);
}

let sampleQuestion,sampleVersion=0,sampleMessage;
function sampleStatus(key){
 sampleMessage=key;
 $('sampleStatus').textContent=t(key);
}
fill('sampleTopic',keys);fill('sampleLevel',levels);
function updateTemplates(){
 $('template').replaceChildren(...templateIds(val('sampleTopic')).map(i=>new Option(t(M1_GENERATORS.templates[i].title),i)));
}
updateTemplates();
async function showSample(){
 const version=++sampleVersion;
 $('keep').disabled=true;sampleStatus('Đang sinh câu…');
 try{
  const q=M1_GENERATORS.generate(+val('template'),seed(),val('sampleLevel'),val('samplePart'));
  await prepareFigure(q);
  if(version!==sampleVersion)return;
  sampleQuestion=q;
  $('sampleText').textContent=q.deBai;
  $('sampleContent').innerHTML=(q.hinh?'<img class="art" src="'+src(q.hinh)+'" alt="'+t('Hình minh họa')+'">':'')+options(q);
  $('sampleSolution').textContent=t('Đáp án:')+' '+q.dapAn+'. '+q.loiGiai;
  sampleStatus(q.dangBai);
  $('keep').disabled=false;
 }catch{if(version===sampleVersion)sampleStatus('Không tạo được câu. Hãy thử lại.')}
}
$('sampleTopic').onchange=()=>{updateTemplates();showSample()};
for(const id of ['template','sampleLevel','samplePart'])$(id).onchange=showSample;
$('reroll').onclick=showSample;
$('keep').onclick=async()=>{
 const q=sampleQuestion;
 $('keep').disabled=true;
 if(bank.some(x=>x.id===q.id||x.deBai===q.deBai)){
  sampleStatus('Câu này đã có trong kho.');return;
 }
 const ok=await save([q,...bank]);
 if(q===sampleQuestion){
  sampleStatus(ok?'Đã lưu vào kho trên máy này.':'Chưa lưu được câu.');
  $('keep').disabled=ok;
 }
};

// Chỉ thay nhãn, không đặt lại bộ lọc, phân bổ hay sinh lại câu đang xem.
for(const button of languageButtons)button.onclick=()=>{
 language=language==='vi'?'en':'vi';
 pref('language',language);
 localizeHeader();
 for(const option of document.querySelectorAll('[data-translate-options] option'))option.textContent=optionLabel(option.value);
 for(const option of $('template').options)option.textContent=t(M1_GENERATORS.templates[option.value].title);
 document.querySelectorAll('.topic-name').forEach((el,i)=>el.textContent=t(M1_TOPICS[keys[i]][0]));
 if($('app').hidden)return;
 refresh(false);
 if(examError)$('error').textContent=t(...examError);
 if(screen===3)list();
 if(screen===5)loadExamHistory();
 if(screen===1||screen===2){previewLabels();localizePdf()}
 if(sampleQuestion){
  $('sampleSolution').textContent=t('Đáp án:')+' '+sampleQuestion.dapAn+'. '+sampleQuestion.loiGiai;
  for(const img of $('sampleContent').querySelectorAll('img'))img.alt=t('Hình minh họa');
 }
 if(sampleMessage)sampleStatus(sampleMessage);
};
