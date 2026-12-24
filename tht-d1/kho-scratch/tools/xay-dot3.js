// Sinh bài Đợt 3 trở đi từ các mô-đun riêng. Không viết lại 200 bài đã kiểm.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
process.chdir(path.join(__dirname,'..'));
vm.runInThisContext(fs.readFileSync('generator.js','utf8')+'\nglobalThis.__compile=compile;');
const rows=new Map(fs.readFileSync('KE_HOACH_500.md','utf8').split('\n').filter(s=>s.startsWith('| S')).map(s=>{let a=s.split('|').slice(1,-1).map(x=>x.trim());return [a[0],a]}));
const roles=new Map(fs.readFileSync('do-hoa/NHU_CAU_VAT_THE.md','utf8').split('\n').filter(l=>/^\| [^|]+ \| [a-z-]+ \|$/.test(l)).map(l=>l.split('|').slice(1,-1).map(s=>s.trim())));
const allocation=JSON.parse(fs.readFileSync('review/dot-3a/d-fix/PHAN_BO_300.json','utf8'));
const all=Object.values(allocation).flat();
assert.equal(new Set(all).size,300);
assert.equal(rows.size,500);
assert(all.every(id=>rows.has(id)));
const base=[...rows.keys()].filter(id=>!all.includes(id));
assert.equal(base.length,200);
assert(base.every(id=>fs.existsSync('data/'+id+'.js')));
for(const [lot,ids] of Object.entries(allocation)){
 assert.equal(ids.length,50,lot);
 for(let g=1;g<=10;g++)assert.equal(ids.filter(id=>+rows.get(id)[2]===g).length,5,lot+' / '+g);
}
function findPath(node,pred,here=[]){
 if(Array.isArray(node)&&typeof node[0]==='string'&&pred(node))return here;
 if(!Array.isArray(node))return null;
 for(let i=0;i<node.length;i++){let hit=findPath(node[i],pred,here.concat(i));if(hit)return hit;}
 return null;
}
const V=n=>['var',n], E=(a,b)=>['=',a,b], L=(a,b)=>['<',a,b], G=(a,b)=>['>',a,b], A=(a,b)=>['+',a,b], M=(a,b)=>['-',a,b], X=(a,b)=>['×',a,b], abs=a=>['math','abs',a], J=(a,b)=>['join',a,b], S=(n,v)=>['set',n,v], C=(n,v)=>['add',n,v], I=(i,l)=>['item',i,l], H=actor=>({actor}), T=(steps,expect)=>({kind:'timeline',steps,expect}), D=delay=>({delay}), P=(x,y,name)=>({point:[x,y],name});
const helpers={V,E,L,G,A,M,X,abs,J,S,C,I,H,T,D,P,findPath};
const modules=fs.readdirSync('tools').filter(f=>/^dot[3-5][ab]-lessons\.cjs$/.test(f)).sort();
const lessons=modules.flatMap(f=>require('./'+f)(helpers));
assert(all.filter(id=>fs.existsSync('data/'+id+'.js')).every(id=>lessons.some(l=>l.id===id)),'Không được làm mất bài đã có trên nhánh ứng viên');
const bounds=[[],[8,15],[15,28],[25,45],[40,75],[60,120]],scale=[[],[4,18],[4,25],[5,35],[5,45],[5,60]];
const dial='<svg xmlns="http://www.w3.org/2000/svg" width="146" height="146" viewBox="0 0 146 146"><circle cx="73" cy="73" r="70" fill="#fffbef" stroke="#244969" stroke-width="4"/>'+Array.from({length:12},(_,i)=>{let n=i+1,a=n*Math.PI/6;return '<text x="'+(73+57*Math.sin(a)).toFixed(2)+'" y="'+(73-57*Math.cos(a)+4).toFixed(2)+'" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="11" fill="#244969">'+n+'</text>'}).join('')+'</svg>';
const newTemps={
 '@bo-so':{w:82,h:60,dir:'dot-3',poses:[2,4,7].map(n=>'<svg xmlns="http://www.w3.org/2000/svg" width="82" height="60"><rect x="2" y="2" width="78" height="56" rx="12" fill="#cfebf6" stroke="#285b75" stroke-width="3"/><text x="41" y="42" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="32" fill="#24435d">'+n+'</text></svg>')},
 '@hoa-mat':{w:82,h:82,dir:'dot-3',poses:['A','B','C','D'].map((label,i)=>'<svg xmlns="http://www.w3.org/2000/svg" width="82" height="82"><g fill="'+['#f3bf79','#e9a6aa','#b6c6ec','#d8bfef'][i]+'" stroke="#78444a" stroke-width="2">'+Array.from({length:6},(_,j)=>'<ellipse cx="41" cy="16" rx="12" ry="15" transform="rotate('+j*60+' 41 41)"/>').join('')+'</g><circle cx="41" cy="41" r="17" fill="#fff4c4" stroke="#9f762b" stroke-width="2"/><text x="41" y="47" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="20" fill="#6b4c2b">'+label+'</text></svg>')},

 '@the-muc':{w:112,h:84,dir:'dot-3',poses:[
 ['A','2','1 ô','#bce6df'],['B','2','2 ô','#bce6df'],['C','3','1 ô','#f8dba7']
 ].map(([label,level,duration,fill])=>'<svg xmlns="http://www.w3.org/2000/svg" width="112" height="84"><rect x="2" y="2" width="108" height="80" rx="12" fill="'+fill+'" stroke="#285a69" stroke-width="3"/><text x="56" y="21" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="16" fill="#24435d">'+label+'</text><text x="56" y="47" text-anchor="middle" font-family="sans-serif" font-size="19" font-weight="bold" fill="#24435d">Mức '+level+'</text><text x="56" y="68" text-anchor="middle" font-family="sans-serif" font-size="13" fill="#24435d">'+duration+'</text></svg>')},

 '@la-cao':{w:96,h:60,dir:'dot-3',poses:['<svg xmlns="http://www.w3.org/2000/svg" width="96" height="60"><path d="M48 30L81 8A47 27 0 1 1 32 5Z" fill="#8cc86b" stroke="#3f834c" stroke-width="3"/><path d="M48 30L14 28M48 30L29 49M48 30L67 50M48 30L42 9" stroke="#d1e8a8" stroke-width="2.5" fill="none"/></svg>']},

 '@na':{w:100,h:65,dir:'dot-3',poses:[
 '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="65"><path d="M2 7Q22 1 50 17Q78 1 98 7L91 43Q73 61 50 43Q27 61 9 43Z" fill="#7189bf" stroke="#283f6c" stroke-width="3"/><ellipse cx="26" cy="27" rx="12" ry="7" fill="#fff"/><ellipse cx="74" cy="27" rx="12" ry="7" fill="#fff"/></svg>',
 '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="65"><path d="M2 7Q22 1 50 17Q78 1 98 7L91 43Q73 61 50 43Q27 61 9 43Z" fill="#e1a44f" stroke="#895124" stroke-width="3"/><ellipse cx="26" cy="27" rx="12" ry="7" fill="#fff"/><ellipse cx="74" cy="27" rx="12" ry="7" fill="#fff"/></svg>'
 ]},

 '@la-thap':{w:90,h:58,dir:'dot-3',poses:['<svg xmlns="http://www.w3.org/2000/svg" width="90" height="58"><ellipse cx="45" cy="29" rx="43" ry="26" fill="#65ab72" stroke="#366d4d" stroke-width="3"/><path d="M45 29L80 9M45 29L12 43M45 29L27 8M45 29L70 48" stroke="#a5d2a0" stroke-width="3" fill="none"/></svg>']},
 '@ngoc-quy':{w:75,h:75,dir:'dot-3',poses:['<svg xmlns="http://www.w3.org/2000/svg" width="75" height="75"><path d="M4 24L22 4H53L71 24L37 71Z" fill="#84e4ef" stroke="#237b9b" stroke-width="3"/><path d="M4 24H71M22 4L29 24L37 71L46 24L53 4" fill="none" stroke="#eefbff" stroke-width="3"/></svg>']},

 '@lop-da':{w:96,h:72,dir:'dot-3',poses:[
 '<svg xmlns="http://www.w3.org/2000/svg" width="96" height="72"><path d="M2 54L16 16L52 3L86 22L94 61L57 70L12 66Z" fill="#63b8ad" stroke="#285a59" stroke-width="3"/><path d="M16 16L47 28L52 3M47 28L86 22M47 28L57 70" fill="none" stroke="#a4dcd1" stroke-width="3"/></svg>',
 '<svg xmlns="http://www.w3.org/2000/svg" width="96" height="72"><path d="M2 54L16 16L52 3L86 22L94 61L57 70L12 66Z" fill="#e6a24d" stroke="#8b5d25" stroke-width="3"/><path d="M16 16L47 28L52 3M47 28L86 22M47 28L57 70" fill="none" stroke="#f8d199" stroke-width="3"/></svg>',
 '<svg xmlns="http://www.w3.org/2000/svg" width="96" height="72"><path d="M2 54L16 16L52 3L86 22L94 61L57 70L12 66Z" fill="#a883c9" stroke="#5d3d86" stroke-width="3"/><path d="M16 16L47 28L52 3M47 28L86 22M47 28L57 70" fill="none" stroke="#dec3f2" stroke-width="3"/></svg>'
 ]},

 '@canh-cay':{w:202,h:126,dir:'dot-3',poses:['<svg xmlns="http://www.w3.org/2000/svg" width="202" height="126" viewBox="0 0 202 126"><path d="M100 122V63L70 30M100 77L137 28M70 30L20 17M137 28L182 17M70 30L69 9M137 28L136 9" stroke="#704629" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M101 118V66L71 33" stroke="#b28053" stroke-width="2" fill="none" stroke-linecap="round"/></svg>']},

 '@mat-gio-tron':{w:146,h:146,dir:'dot-3',poses:[dial.replace('</svg>','<path d="M73 73V23l-5 9m5-9 5 9" stroke="#b65327" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')]},
 '@cot-bong':{w:28,h:120,dir:'dot-3',poses:['<svg xmlns="http://www.w3.org/2000/svg" width="28" height="120" viewBox="0 0 28 120"><rect x="10" y="2" width="8" height="114" rx="3" fill="#526f82"/><rect x="2" y="114" width="24" height="4" rx="2" fill="#2b4b61"/></svg>']},

 '@vong-bao':{w:100,h:100,dir:'dot-3',poses:[
 '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100"><circle cx="50" cy="50" r="47" fill="none" stroke="#12415d" stroke-width="3" stroke-dasharray="14 4"/><circle cx="50" cy="50" r="44" fill="#fff5d9" fill-opacity=".35" stroke="#f9b968" stroke-width="2"/></svg>'
 ]},
 '@bong-nho':{w:48,h:48,dir:'dot-3',poses:[
 '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48"><circle cx="24" cy="24" r="22" fill="#f8b957" stroke="#9b5920" stroke-width="3"/><path d="M10 15Q21 6 30 12" stroke="#fff4cb" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
 ]},
 '@thanh-chan':{w:18,h:118,dir:'dot-3',poses:[
 '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="118" viewBox="0 0 18 118"><rect x="1" y="1" width="16" height="116" rx="7" fill="#7bcdd9" stroke="#20536d" stroke-width="2"/><circle cx="9" cy="59" r="5" fill="#fff6ce"/></svg>'
 ]},
 '@hai-vach':{w:180,h:140,dir:'dot-3',poses:[
 '<svg xmlns="http://www.w3.org/2000/svg" width="180" height="140" viewBox="0 0 180 140"><path d="M30 20H147" stroke="#943e26" stroke-width="4" stroke-dasharray="5 3"/><path d="M30 120H147" stroke="#244969" stroke-width="4" stroke-dasharray="5 3"/><rect x="146" y="6" width="33" height="22" rx="4" fill="#fff5d9"/><rect x="146" y="106" width="33" height="22" rx="4" fill="#e2f5fc"/><text x="162" y="21" font-size="12" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#943e26">50</text><text x="162" y="121" font-size="12" font-family="sans-serif" font-weight="bold" text-anchor="middle" fill="#244969">-50</text></svg>'
 ]},
 '@mat-dong-ho':{w:146,h:146,dir:'dot-3',poses:[dial]},
 '@moc-phai':{w:56,h:88,dir:'dot-3',poses:[
 '<svg xmlns="http://www.w3.org/2000/svg" width="56" height="88" viewBox="0 0 56 88"><path d="M28 8V80" stroke="#37485b" stroke-width="5"/><path d="M28 10L52 23L28 37Z" fill="#da824d" stroke="#623b25" stroke-width="2"/><circle cx="28" cy="44" r="6" fill="#da824d"/></svg>',
 '<svg xmlns="http://www.w3.org/2000/svg" width="56" height="88" viewBox="0 0 56 88"><path d="M28 8V80" stroke="#37485b" stroke-width="5"/><path d="M28 10L52 23L28 37Z" fill="#b95e3f" stroke="#623b25" stroke-width="2"/><circle cx="28" cy="44" r="6" fill="#b95e3f"/></svg>'
 ]},
 '@kim-gio':{w:120,h:120,dir:'dot-3',poses:[
 '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120"><circle cx="60" cy="60" r="6" fill="#244969"/><path d="M61 60H108L92 49M108 60L92 71" stroke="#244969" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>',
 '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120"><circle cx="60" cy="60" r="6" fill="#ad532b"/><path d="M61 60H108L92 49M108 60L92 71" stroke="#ad532b" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'
 ]},
 '@may':{w:120,h:70,dir:'dot-3',poses:[
 '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="70" viewBox="0 0 120 70"><path d="M25 60Q5 52 11 34Q15 21 35 25Q38 6 59 8Q82 5 88 27Q110 23 113 44Q111 61 92 61Z" fill="#dcebf1" stroke="#648ba0" stroke-width="3"/></svg>',
 '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="70" viewBox="0 0 120 70"><path d="M25 60Q5 52 11 34Q15 21 35 25Q38 6 59 8Q82 5 88 27Q110 23 113 44Q111 61 92 61Z" fill="#92b9ce" stroke="#648ba0" stroke-width="3"/></svg>'
 ]},
 '@rem':{w:164,h:136,dir:'dot-3',poses:[
 '<svg xmlns="http://www.w3.org/2000/svg" width="164" height="136" viewBox="0 0 164 136"><rect x="1" y="1" width="162" height="134" rx="4" fill="#b25266" stroke="#54283b" stroke-width="2"/><path d="M28 4v128M55 4v128M82 4v128M109 4v128M136 4v128" stroke="#813d51" stroke-width="3"/></svg>',
 '<svg xmlns="http://www.w3.org/2000/svg" width="164" height="136" viewBox="0 0 164 136"><rect x="1" y="1" width="162" height="134" rx="4" fill="#d3a6b0" stroke="#54283b" stroke-width="2"/><path d="M28 4v128M55 4v128M82 4v128M109 4v128M136 4v128" stroke="#aa7885" stroke-width="3"/></svg>'
 ]}
};
const used={},catalog=[],criteria={},art={};
const assigned=new Set();
for(const lesson of lessons){
 const id=lesson.id,row=rows.get(id),lot=Object.keys(allocation).find(k=>allocation[k].includes(id));
 assert(row&&lot,id); assert(!assigned.has(id),id);assigned.add(id);
 const level=+row[3], [grade,time]=scale[level];
 const names=row[5].split(', '),objects=row[6]==='—'?[]:row[6].split(', ');
 const expected=[...names,...objects.map(s=>s.replace(/ (?:\([^)]+\)|\[dự kiến [a-z0-9-]+\])$/,''))];
 const pixar=[...names.map(n=>roles.get(n)),...objects.map(s=>'@'+s.match(/\(([a-z0-9-]+)\)|\[dự kiến ([a-z0-9-]+)\]/).slice(1).find(Boolean))];
 assert(pixar.every(Boolean),id);assert.equal(lesson.positions.length,expected.length,id);
 for(const key of pixar)if(newTemps[key])used[key]=newTemps[key];
 const count=[...new Set(lesson.scripts.map(s=>s[0]))].reduce((n,actor)=>n+Object.values(globalThis.__compile(lesson.scripts,actor,false,{})).filter(b=>!b.shadow).length,0);
 assert(count>=bounds[level][0]&&count<=bounds[level][1],id+' '+count+' khối, cần '+bounds[level].join('–'));
 assert(lesson.scripts.length<=10,id);assert(lesson.gestures.length>=3,id);
 assert(/^[^:]+:\s*\S/.test(lesson.hint),id+' gợi ý cần tiêu đề và chỉ dẫn');
 assert(lesson.gestures.every(g=>g.steps.length&&Object.keys(g.expect).length),id);
 assert(!/"(note|play|rest|volume|tempo)"/.test(JSON.stringify(lesson.scripts)),id+' không tạo âm thanh');
 const bug=lesson.bug(lesson.scripts);assert(bug.path,id);
 catalog.push({id,index:+row[2]-1,n:11,batch:+lot[0],lot,title:row[1],level,grade,time,topics:row[7].split(', '),goal:row[4],actors:expected,color:false,control:row[8]});
 criteria[id]=lesson.criteria;art[id]=[pixar,lesson.bg];
 const body={scripts:lesson.scripts,vars:lesson.vars||[],lists:lesson.lists||{},hiddenVars:lesson.hiddenVars||[],bugs:[bug],count:1,tests:lesson.gestures[0].expect,hint:lesson.hint,positions:lesson.positions,upright:lesson.upright??true,sizes:lesson.sizes,layers:lesson.layers,round:{mode:'gesture',target:lesson.dragActor||0,taps:1,guide:lesson.guide,call:row[9],alt:4,gestures:lesson.gestures}};
 for(const k of ['visibleLists','printCompact','pen','rotationStyle'])if(lesson[k])body[k]=lesson[k];
 fs.writeFileSync('data/'+id+'.js','makeLesson('+JSON.stringify(id)+', '+JSON.stringify(body,null,2)+');\n');
 console.log(id,count,'khối');
}
fs.mkdirSync('do-hoa/pixar3d/dot-3',{recursive:true});
for(const [c,obj] of Object.entries(used))obj.poses.forEach((s,i)=>fs.writeFileSync('do-hoa/pixar3d/dot-3/'+c.slice(1)+'-'+(i+1)+'.svg',s));
fs.writeFileSync('dot3.js','// Bài mới đợt 3+; tài nguyên tạm chờ M duyệt.\nconst newStandIns = '+JSON.stringify(used)+';\nObject.assign(standIns,newStandIns);\nfor(const [code,obj] of Object.entries(newStandIns))obj.poses.forEach((svg,i)=>{pixarCache["do-hoa/pixar3d/"+obj.dir+"/"+code.slice(1)+"-"+(i+1)+".svg"]=svg;});\nconst expansionLessons='+JSON.stringify(catalog,null,2)+';\ncatalog.push(...expansionLessons);\ncatalog.sort((a,b)=>a.id.localeCompare(b.id));\nObject.assign(pixarArt,'+JSON.stringify(art,null,2)+');\nObject.assign(criteria,'+JSON.stringify(criteria,null,2)+');\n');

// Danh sách độc lập từ mô-đun nguồn để kiểm loader, bộ lọc và đóng gói.
fs.writeFileSync('tests/expected-expansions.json',JSON.stringify(Object.fromEntries([3,4,5].map(b=>[b,catalog.filter(p=>p.batch===b).map(p=>p.id).sort()]).filter(([,ids])=>ids.length)),null,2)+'\n');
