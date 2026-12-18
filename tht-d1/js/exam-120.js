(function () {
  'use strict';
  const bank = Array.isArray(window.D1Exam120) ? window.D1Exam120 : [];
  const base = '../tht-d1-120/';
  const $ = id => document.getElementById(id);
  const get = id => $('d120-' + id);
  const copy = {
    min60:['60 phút','60 minutes'], min120:['120 phút','120 minutes'],
    stat120:['Đề 120 phút','120-minute exams'],
    allLevels:['Tất cả mức độ','All levels'], allTopics:['Tất cả chủ đề','All topics'],
    easy:['Dễ','Easy'], medium:['Trung bình','Intermediate'], hard:['Nâng cao','Advanced'],
    detail:['Nội dung kịch bản','Scenario content'],
    rule:['Yêu cầu lập trình','Programming requirements'],
    cases:['Tình huống và điều kiện hoàn thành','Cases and completion criteria'],
    random:['Chọn đề ngẫu nhiên theo mức','Pick a random exam by level'],
    pdf:['Xem đề & PDF','View exam PDF'], zip:['Tải gói Scratch','Download Scratch package'],
    student:['ZIP học sinh','Student ZIP'], teacher:['ZIP giáo viên','Teacher ZIP'],
    static:['Đề 120 phút dùng bản PDF và gói Scratch có sẵn.','120-minute exams use ready-made PDF and Scratch files.'],
    loading:['Đang tải nội dung đề…','Loading scenario details…'],
    error:['Chưa tải được nội dung. Vẫn có thể mở PDF.','Could not load details. You can still open the PDF.'],
    empty:['Không có đề phù hợp.','No matching exams.']
  };
  const t = k => copy[k][document.documentElement.lang === 'en' ? 1 : 0];
  const sources = Array.isArray(window.D1Exam120Sources) ? window.D1Exam120Sources : [];
  const pending = new Map();
  function request(file) {
    if (!file) return Promise.reject(new Error('No data shard'));
    if (!pending.has(file)) {
      pending.set(file, fetch(base + 'data/' + file).then(r => {
        if (!r.ok) throw new Error('Exam data unavailable');
        return r.json();
      }).catch(err => { pending.delete(file); throw err; }));
    }
    return pending.get(file);
  }
  function textNode(el, key) {
    el.removeAttribute('data-i18n');
    el.setAttribute('data-120',key);
    el.textContent = t(key);
  }
  function labelFor(id, key) { textNode(get(id).closest('label').querySelector('span'), key); }
  function op(value, label, lang) {
    const e = new Option(label, value);
    if (lang) e.lang = lang;
    return e;
  }
  function names(xs) { return (xs || []).map(x => x.name).filter(Boolean).join(', '); }
  function set(id, value) { get(id).value = value || ''; }
  function status(key) { textNode(get('status'), key); }
  let active = false, layout, slots, selected, rows = [], token = 0;
  function show() {
    const myToken = ++token;
    const row = selected;
    ['edBackdrops','edSprites','edStory','edPart1','edPart2'].forEach(id => set(id,''));
    get('rubricEditor').replaceChildren();
    set('edCode',row?.[0]); set('edTitle',row?.[1]);
    ['btnApplyCompose','btnSaveHistory'].forEach(id => { get(id).disabled = !row; });
    const note = get('status');
    note.hidden = false;
    if (!row) { status('empty'); return; }
    status('loading');
    request(sources[row[6]]).then(exams => {
      if (token !== myToken) return;
      const ex = exams.find(e => e.code === row[0]);
      if (!ex) throw new Error('Selected exam not found');
      set('edBackdrops',names(ex.backdrops)); set('edSprites',names(ex.sprites));
      set('edStory',ex.context); set('edPart1',(ex.rules || ex.required || []).join('\n'));
      set('edPart2',[...(ex.timedEvents || []),...(ex.exceptions || []),...(ex.extensions || []),ex.measurable].filter(Boolean).join('\n'));
      const vi = document.createElement('div'); vi.lang = 'vi';
      for (const [criterion, points] of ex.rubric || []) {
        const line = document.createElement('p');
        line.className = 'd120-note'; line.textContent = criterion + ' · ' + points;
        vi.append(line);
      }
      get('rubricEditor').append(vi);
      status('static');
    }).catch(() => { if (token === myToken) status('error'); });
  }
  function filter() {
    const level = get('cfgLevel').value, topic = get('cfgTopic').value;
    rows = bank.filter(e => (level === 'all' || e[2] === level) && (topic === 'all' || e[4] === topic));
    const sel = get('cfgScenario');
    sel.replaceChildren(...rows.map(e => op(e[0], '[' + e[0] + ' · ' + e[3] + '] ' + e[1], 'vi')));
    get('btnRandomExam').disabled = sel.disabled = !rows.length;
    const next = rows.find(e => e[0] === selected?.[0]) || rows[0];
    if (next !== selected || token === 0) { selected = next; show(); }
    if (selected) sel.value = selected[0];
  }
  function options() {
    const levels = get('cfgLevel'), topics = get('cfgTopic');
    const oldLevel = levels.value || 'all', oldTopic = topics.value || 'all';
    levels.replaceChildren(op('all', t('allLevels')), ...['easy','medium','hard'].map(k => op(k, t(k))));
    const counts = new Map();
    bank.forEach(e => counts.set(e[4], (counts.get(e[4]) || 0) + 1));
    topics.replaceChildren(op('all', t('allTopics') + ' (' + counts.size + ')'),
      ...Array.from(counts, ([k,n]) => op(k,k + ' (' + n + ')','vi')));
    levels.value = oldLevel; topics.value = oldTopic;
  }
  function render() {
    document.querySelectorAll('[data-120]').forEach(n => { n.textContent = t(n.getAttribute('data-120')); });
    if (active) { options(); filter(); }
  }
  function setMode(is120) {
    if (!layout || active === is120) return;
    const duration = $('edDuration');
    const keepFocus = document.activeElement === duration;
    active = is120;
    $('composeLayout').hidden = is120;
    layout.hidden = !is120;
    const slot = slots[is120 ? 1 : 0];
    slot.before(duration);
    if (keepFocus) duration.focus({preventScroll:true});
    render();
  }
  function openAsset(type) {
    if (!selected) return;
    const code = selected[0], link = document.createElement('a');
    link.href = base + ({pdf:'pdf/' + code + '.pdf', student:'goi-hoc-sinh/' + code + '_HocSinh.zip',
      teacher:'goi-giao-vien/' + code + '_GiaoVien.zip'}[type]) + (type === 'teacher' ? '' : '?v=d1-headings');
    if (type === 'pdf') { link.rel = 'noopener'; link.target = '_blank'; }
    else link.download = '';
    document.body.append(link); link.click(); link.remove();
  }
  function init() {
    const original = $('composeLayout');
    layout = original.cloneNode(true);
    layout.id = 'composeLayout120'; layout.hidden = true;
    layout.querySelectorAll('[id]').forEach(el => { el.id = 'd120-' + el.id; });
    const makeSlot = () => { const s = document.createElement('span'); s.hidden = true; return s; };
    slots = [makeSlot(),makeSlot()];
    $('edDuration').after(slots[0]);
    layout.querySelector('#d120-edDuration').replaceWith(slots[1]);
    original.after(layout);
    layout.querySelectorAll('input, textarea').forEach(el => { el.readOnly = true; el.lang = 'vi'; });
    ['btnShuffleFlavor','btnResetScenario','btnAddRubric','btnBalanceRubric','rubricSumBadge'].forEach(id => { get(id).hidden = true; });
    get('rubricEditor').replaceChildren();
    set('edYear','—'); set('edSubmitFile','D1.sb3'); set('edContestName','HỘI THI TIN HỌC TRẺ CẤP TRƯỜNG');
    textNode(layout.querySelector('[data-i18n="editTitle"]'), 'detail');
    textNode(get('btnRandomExam').querySelector('span'),'random');
    labelFor('edPart1','rule'); labelFor('edPart2','cases');
    const preview = get('btnApplyCompose'), zip = get('btnSaveHistory');
    textNode(preview,'pdf'); textNode(zip,'zip');
    const zipLinks = document.createElement('div');
    zipLinks.className = 'row d120-zip-links'; zipLinks.id = 'd120-downloads'; zipLinks.hidden = true;
    zip.setAttribute('aria-controls',zipLinks.id); zip.setAttribute('aria-expanded','false');
    const note = document.createElement('p');
    note.id = 'd120-status'; note.className = 'd120-note'; note.setAttribute('role','status');
    preview.parentElement.after(zipLinks,note);
    for (const type of ['student','teacher']) {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'btn-sm';
      textNode(b,type); b.addEventListener('click',() => openAsset(type)); zipLinks.append(b);
    }
    preview.addEventListener('click',() => openAsset('pdf'));
    zip.addEventListener('click',() => { zipLinks.hidden = !zipLinks.hidden; zip.setAttribute('aria-expanded',String(!zipLinks.hidden)); });
    ['cfgLevel','cfgTopic'].forEach(id => get(id).addEventListener('change',filter));
    get('cfgScenario').addEventListener('change', function () { selected = rows.find(e => e[0] === this.value); show(); });
    get('btnRandomExam').addEventListener('click',() => {
      const pool = rows.length > 1 ? rows.filter(e => e !== selected) : rows;
      if (pool.length) { selected = pool[Math.floor(Math.random() * pool.length)]; get('cfgScenario').value = selected[0]; show(); }
    });
    render();
  }
  window.D1Exam120UI = {init,render,setMode};
})();
