'use strict';
let syncMessage='',syncWarning=false,syncSession=new AbortController(),syncing=false,repeatSync=false;
const syncConfigured=()=>validSyncUrl(pref('syncUrl'))&&!!pref('syncKey');
function renderSync(){
 const visible=$('syncKey').type==='text';
 labelButton($('syncEye'),t(visible?'Ẩn mã kết nối':'Hiện mã kết nối'));
 const last=Number(pref('syncTime'));
 $('syncStatus').textContent=syncMessage?t(syncMessage):
  !syncConfigured()?t('Chưa cài đồng bộ'):!navigator.onLine?t('Mất mạng'):
  last?t('Đồng bộ lần cuối lúc {0}',historyDate(last)):t('Đã lưu cài đặt');
 $('syncStatus').classList.toggle('warn',syncWarning);
 $('syncOff').disabled=!pref('syncUrl')&&!pref('syncKey');
 $('syncNow').disabled=$('syncTest').disabled=syncing;
}
function syncStatus(message='',warning=false){
 syncMessage=message;syncWarning=warning;renderSync();
}
function initSync(){
 syncSession.abort();syncSession=new AbortController();
 syncing=repeatSync=false;
 $('syncUrl').value=pref('syncUrl')||'';
 $('syncKey').value=pref('syncKey')||'';
 $('syncKey').type='password';
 syncStatus();
}
function checkSettings(){
 if(validSyncUrl(val('syncUrl'))&&val('syncKey'))return true;
 syncStatus('Nhập địa chỉ ứng dụng Google Apps Script kết thúc bằng /exec và mã kết nối.',true);
 return false;
}
$('syncEye').onclick=()=>{
 $('syncKey').type=$('syncKey').type==='text'?'password':'text';
 renderSync();
};
$('syncSave').onclick=()=>{
 if(!checkSettings())return;
 try{
  localStorage.removeItem('m1.syncKey');
  localStorage.removeItem('m1.syncTime');
  localStorage.setItem('m1.syncUrl',val('syncUrl'));
  localStorage.setItem('m1.syncKey',val('syncKey'));
  initSync();
 }catch{syncStatus('Không lưu được cài đặt trên máy này.',true)}
};
$('syncOff').onclick=()=>{
 if(!confirm(t('Xóa địa chỉ và mã kết nối trên máy này? Lịch sử đề sẽ được giữ lại.')))return;
 try{
  for(const name of ['syncKey','syncUrl','syncTime'])localStorage.removeItem('m1.'+name);
  initSync();
 }catch{syncStatus('Không lưu được cài đặt trên máy này.',true)}
};
$('syncTest').onclick=()=>{if(checkSettings())runSync('ping')};
$('syncNow').onclick=()=>{
 if(!checkSettings())return;
 if(val('syncUrl')!==pref('syncUrl')||val('syncKey')!==pref('syncKey')){
  syncStatus('Hãy lưu cài đặt trước khi đồng bộ.',true);return;
 }
 runSync();
};
window.addEventListener('storage',e=>{
 if(!$('app').hidden&&(!e.key||['m1.syncUrl','m1.syncKey'].includes(e.key)))initSync();
});
window.addEventListener('offline',()=>{if(syncConfigured())syncStatus('Mất mạng')});
window.addEventListener('online',()=>{if(!$('app').hidden)runSync()});

async function runSync(action='list',key){
 const ping=action==='ping',lookup=action==='get';
 if(!ping&&!syncConfigured())return;
 if(!navigator.onLine){syncStatus('Mất mạng');return}
 // Gộp các yêu cầu nền, nhưng không để tra mã phải chờ cả lịch sử.
 if(!lookup&&syncing){repeatSync=true;return}
 const {signal}=syncSession;
 if(!lookup)syncing=true;
 syncStatus(ping||lookup?'Đang kiểm tra…':'Đang đồng bộ…');
 try{
  const client=driveClient(ping?val('syncUrl'):pref('syncUrl'),ping?val('syncKey'):pref('syncKey'),signal);
  if(ping)await client.ping();
  else if(lookup)await lookupExam(client,examStore,db,key);
  else{
   await syncHistory(client,examStore,db);
   if(signal.aborted)return;
   pref('syncTime',Date.now());
   if(exam){
    const current=exam,saved=await examStore.get(db,current.key);
    if(exam===current&&(!saved||modified(saved)>modified(current))){
     exam=saved;
     if(!exam)pref('lastExam','null');
     if(screen===1||screen===2)tab(screen);
    }
   }
  }
  if(!signal.aborted)syncStatus(ping||lookup?'Đã kết nối':'');
 }catch(error){
  if(!signal.aborted)syncStatus(!navigator.onLine?'Mất mạng':error.message==='unauthorized'?'Sai mã kết nối':'Lỗi đồng bộ. Hãy thử lại.',true);
 }finally{
  if(!signal.aborted&&!lookup){
   syncing=false;renderSync();
   if(screen===5&&!ping)loadExamHistory();
   if(repeatSync){repeatSync=false;runSync()}
  }
 }
}
