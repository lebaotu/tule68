'use strict';
// Giữ mã 001 và 1 là cùng một mã. Không sửa kho "kho" từ bản cũ.
const examKey=(year,code)=>[year.trim().toUpperCase(), /^(\d+)$/.test(code.trim())?code.trim().replace(/^0+(?=\d)/,''):code.trim().toUpperCase()];
function historyRequest(db,names,mode,operation){
 return new Promise((resolve,reject)=>{
  if(!db){reject(new Error('No database'));return;}
  const tx=db.transaction(names,mode), req=operation(tx);
  tx.oncomplete=()=>resolve(req?.result);
  tx.onabort=tx.onerror=()=>reject(tx.error||req?.error||new Error('Storage failed'));
 });
}
const examStore={
 get:(db,key)=>historyRequest(db,'de','readonly',tx=>tx.objectStore('de').get(key)),
 list:db=>historyRequest(db,'lichSuDe','readonly',tx=>tx.objectStore('lichSuDe').getAll()),
 add:(db,draft)=>historyRequest(db,['de','lichSuDe'],'readwrite',tx=>{
  const {key,code,year,time,createdAt,parts}=draft;
  tx.objectStore('lichSuDe').add({key,code,year,time,createdAt,counts:parts.map(p=>p.length)});
  return tx.objectStore('de').add(draft);
 }),
 remove:(db,key)=>historyRequest(db,['de','lichSuDe'],'readwrite',tx=>{
  tx.objectStore('lichSuDe').delete(key);
  return tx.objectStore('de').delete(key);
 }),
 clear:db=>historyRequest(db,['de','lichSuDe'],'readwrite',tx=>{
  tx.objectStore('lichSuDe').clear();
  return tx.objectStore('de').clear();
 }),
};
function examStamp(date){
 return new Date(date).toISOString().replace(/[-:]/g,'').replace('.','-');
}
