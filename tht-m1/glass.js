/* Cài đặt giao diện M1 — gọn: kính 3 mức, dẫn lối, tia sáng, tự hạ máy yếu. Đồng bộ thêm sau vào đây. */
(function(){
var H=document.documentElement,K='m1.glass',pref={level:'auto',focus:true,sweep:true,autoDrop:true};
try{Object.assign(pref,JSON.parse(localStorage.getItem(K)||'{}'))}catch(e){}
function weak(){var n=navigator;return (n.hardwareConcurrency&&n.hardwareConcurrency<=4)||(n.deviceMemory&&n.deviceMemory<=4)||(n.connection&&n.connection.saveData)}
function eff(){return pref.level==='auto'?(weak()?'light':'full'):pref.level}
function save(){try{localStorage.setItem(K,JSON.stringify(pref))}catch(e){}}
function apply(){H.dataset.glass=eff();H.dataset.focusGlass=pref.focus?'on':'off';H.dataset.sweep=(pref.sweep&&eff()!=='light')?'on':'off'}
apply();
var en=function(){try{return localStorage.getItem('m1.language')==='en'}catch(e){return false}};
var T={'Cài đặt':'Settings','Giao diện':'Appearance','Tự động':'Auto','Sáng':'Light','Tối':'Dark','Kính':'Glass','Đầy đủ':'Full','Cân bằng':'Balanced','Nhẹ':'Light','Kính dẫn lối':'Focus glass','Tia sáng nút':'Button sweep','Tự hạ máy yếu':'Auto-drop if slow','Đồng bộ':'Sync','Sắp có':'Soon','Đóng':'Close'};
function tr(s){return en()?(T[s]||s):s}
var gear='<svg class="ic" aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.2"/><path d="M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3M5.5 5.5l2.1 2.1M16.4 16.4l2.1 2.1M18.5 5.5l-2.1 2.1M7.6 16.4l-2.1 2.1"/></svg>';
document.querySelectorAll('.theme').forEach(function(b){
 var s=document.createElement('button');s.type='button';s.className='round settings-btn';s.innerHTML=gear;
 s.setAttribute('aria-label',tr('Cài đặt'));s.title=tr('Cài đặt');b.after(s);
 s.onclick=function(){paint();dlg.showModal()};
});
var dlg=document.createElement('dialog');dlg.id='setDialog';document.body.appendChild(dlg);
function seg(name,opts,val){return '<div class="set-seg" data-seg="'+name+'">'+opts.map(function(o){return '<button type="button" data-v="'+o[0]+'" class="'+(o[0]===val?'on':'')+'">'+tr(o[1])+'</button>'}).join('')+'</div>'}
function sw(name,on){return '<input type="checkbox" class="set-sw" data-sw="'+name+'"'+(on?' checked':'')+'>'}
function themeVal(){try{return localStorage.getItem('m1.theme')||'Tự động'}catch(e){return 'Tự động'}}
function paint(){
 dlg.innerHTML='<div class="bar"><h2>'+gear+tr('Cài đặt')+'</h2><button type="button" id="setClose">'+tr('Đóng')+'</button></div>'
 +'<div class="set-row"><b>'+tr('Giao diện')+'</b>'+seg('theme',[['Tự động','Tự động'],['Sáng','Sáng'],['Tối','Tối']],themeVal())+'</div>'
 +'<div class="set-row"><b>'+tr('Kính')+'</b>'+seg('level',[['auto','Tự động'],['full','Đầy đủ'],['balanced','Cân bằng'],['light','Nhẹ']],pref.level)+'</div>'
 +'<div class="set-row"><b>'+tr('Kính dẫn lối')+'</b>'+sw('focus',pref.focus)+'</div>'
 +'<div class="set-row"><b>'+tr('Tia sáng nút')+'</b>'+sw('sweep',pref.sweep)+'</div>'
 +'<div class="set-row"><b>'+tr('Tự hạ máy yếu')+'</b>'+sw('autoDrop',pref.autoDrop)+'</div>'
 +'<div class="set-row"><b>'+tr('Đồng bộ')+'</b><span class="set-soon">'+tr('Sắp có')+'</span></div>';
 dlg.querySelector('#setClose').onclick=function(){dlg.close()};
 dlg.querySelectorAll('[data-seg]').forEach(function(g){g.querySelectorAll('button').forEach(function(b){b.onclick=function(){
   if(g.dataset.seg==='theme'){try{localStorage.setItem('m1.theme',b.dataset.v)}catch(e){}
     var d=b.dataset.v==='Tối'||(b.dataset.v==='Tự động'&&matchMedia('(prefers-color-scheme: dark)').matches);
     H.dataset.theme=d?'dark':'light';}
   else{pref.level=b.dataset.v;save();apply()}
   paint();}})});
 dlg.querySelectorAll('[data-sw]').forEach(function(c){c.onchange=function(){pref[c.dataset.sw]=c.checked;save();apply()}});
}
/* Tự hạ một mức nếu FPS < 40 kéo dài (chỉ khi đang Đầy đủ/Cân bằng tự động) */
if(pref.autoDrop&&eff()!=='light'&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
 var frames=0,t0=performance.now(),dropped=false;
 (function loop(t){frames++;if(t-t0>=3000){var fps=frames*1000/(t-t0);frames=0;t0=t;
   if(fps<40&&!dropped){dropped=true;H.dataset.glass=eff()==='full'?'balanced':'light';if(H.dataset.glass==='light')H.dataset.sweep='off';return}}
  requestAnimationFrame(loop)})(t0);
}
})();
