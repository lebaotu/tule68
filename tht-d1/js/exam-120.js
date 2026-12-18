(function () {
  'use strict';
  const copy = {
    mode:['Chọn kho đề theo thời lượng','Choose a bank by duration'],
    min60:['60 phút','60 minutes'], count750:['750 đề · Soạn và biên tập','750 exams · Compose and edit'],
    min120:['120 phút','120 minutes'], count500:['500 đề · PDF và gói Scratch','500 exams · PDF and Scratch packages'],
    nav:['Đề 120 phút','120-minute exams'], stat120:['Đề 120 phút','120-minute exams'], badge500:['500 đề','500 exams'],
    heading:['Đề 120 phút','120-minute exams'],
    lead:['Chọn đề để xem PDF A4 hoặc tải gói Scratch. Tệp nộp: D1.sb3.',
          'Choose an exam to view the A4 PDF or download its Scratch package. Submission file: D1.sb3.'],
    search:['Tìm mã hoặc tên đề','Find by exam code or title'],
    example:['Ví dụ: H134','Example: H134'],
    level:['Mức độ','Difficulty'],allLevels:['Tất cả mức độ','All difficulty levels'],
    track:['Chủ đề','Topic'], allTracks:['Tất cả chủ đề','All topics'],
    random:['Chọn ngẫu nhiên','Pick at random'], prev:['Trang trước','Previous'], next:['Trang sau','Next'],
    pdf:['Xem PDF','View PDF'], student:['ZIP học sinh','Student ZIP'], teacher:['ZIP giáo viên','Teacher ZIP'],
    noMatch:['Không tìm thấy đề phù hợp.','No matching exams.'],
    noData:['Chưa có dữ liệu kho 120 phút trong bản này.','The 120-minute bank is unavailable in this copy.'],
    page:['Trang','Page'], selected:['Đã chọn','Selected']
  };
  const $ = id => document.getElementById(id);
  const t = k => copy[k][document.documentElement.lang === 'en' ? 1 : 0];
  const base = '../tht-d1-120/';
  const perPage = 12;
  const bank = Array.isArray(window.D1Exam120) ? window.D1Exam120 : [];
  const normalized = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').trim();
  const indexed = bank.map(e => ({e, key:normalized(e[0] + ' ' + e[1])}));
  let page = 0, selected = '';
  function element(tag, text, className) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (className) node.className = className;
    return node;
  }
  function filter() {
    const q = normalized($('d120Search').value);
    const level = $('d120Level').value;
    const track = $('d120Track').value;
    return indexed.filter(({e,key}) => (!q || key.includes(q)) && (!level || e[2] === level) && (!track || e[4] === track));
  }
  function card(item) {
    const [code,title,,level,track,style] = item.e;
    const node = element('article');
    node.id = 'card-' + code;
    node.tabIndex = -1;
    const heading = element('h3',title);
    heading.lang = 'vi';
    const desc = element('p', [level,track,style].join(' · '));
    desc.lang = 'vi';
    const actions = element('div', '', 'd120-actions');
    [
      ['pdf','pdf/' + code + '.pdf'],
      ['student','goi-hoc-sinh/' + code + '_HocSinh.zip'],
      ['teacher','goi-giao-vien/' + code + '_GiaoVien.zip']
    ].forEach(([type,path]) => {
      const a = element('a',t(type));
      a.href = base + path;
      a.setAttribute('aria-label',t(type) + ' · ' + code);
      if (type === 'pdf') {
        a.target = '_blank';
        a.rel = 'noopener';
      } else a.download = '';
      actions.append(a);
    });
    node.append(element('span',code,'d120-code'),heading,desc,actions);
    return node;
  }
  function render() {
    document.querySelectorAll('[data-120]').forEach(node => { node.textContent = t(node.getAttribute('data-120')); });
    document.querySelectorAll('[data-120-label]').forEach(node => node.setAttribute('aria-label',t(node.getAttribute('data-120-label'))));
    document.querySelectorAll('[data-120-placeholder]').forEach(node => { node.placeholder = t(node.getAttribute('data-120-placeholder')); });
    if ($('pane-de-120').hidden) return;
    const results = filter();
    const totalPages = Math.max(1,Math.ceil(results.length / perPage));
    page = Math.max(0,Math.min(page,totalPages-1));
    const start = page * perPage;
    const end = Math.min(start+perPage, results.length);
    const status = !bank.length ? t('noData') : !results.length ? t('noMatch') : (start+1) + '–' + end + ' / ' + results.length + (selected ? ' · ' + t('selected') + ': ' + selected : '');
    $('d120Count').textContent = status;
    $('d120List').replaceChildren(...results.slice(start,end).map(card));
    $('d120Prev').disabled = page === 0;
    $('d120Next').disabled = page === totalPages-1;
    $('d120Paging').hidden = totalPages < 2;
    $('d120Page').textContent = t('page') + ' ' + (page+1) + '/' + totalPages;
    $('d120Random').disabled = results.length === 0;
  }
  function init() {
    const track = $('d120Track');
    for (const name of new Set(bank.map(e => e[4]))) {
      const option = element('option',name);
      option.value = name;
      option.lang = 'vi';
      track.append(option);
    }
    const reset = () => { page = 0; selected = ''; render(); };
    $('d120Search').addEventListener('input',reset);
    track.addEventListener('change',reset);
    $('d120Level').addEventListener('change',reset);
    const move = offset => {
      page += offset;
      selected = '';
      render();
      const first = $('d120List').firstElementChild;
      if (first) first.focus();
    };
    $('d120Prev').addEventListener('click',() => move(-1));
    $('d120Next').addEventListener('click',() => move(1));
    $('d120Random').addEventListener('click',() => {
      const results = filter();
      if (!results.length) return;
      const i = Math.floor(Math.random()*results.length);
      page = Math.floor(i/perPage);
      selected = results[i].e[0];
      render();
      $('card-' + selected).focus();
    });
    render();
  }
  window.D1Exam120UI = {init,render};
})();
