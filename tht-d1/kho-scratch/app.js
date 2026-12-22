const $ = (s) => document.querySelector(s);
const symbols = {
  sun: 'M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5M16 12a4 4 0 1 1-8 0 4 4 0 1 1 8 0',
  find: 'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0m-2 5 6 6',
  down: 'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
  next: 'M4 12h16m-7-7 7 7-7 7',
  back: 'M20 12H4m7-7-7 7 7 7',
  clock: 'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M12 6v6l4 2',
  book: 'M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14',
  print: 'M6 8V3h12v5M6 17H3V8h18v9h-3M6 13h12v8H6Z',
  screen: 'M2 4h20v13H2ZM12 17v4m-5 0h10',
  flag: 'M5 22V3q4-2 8 0t7 0v10q-3 2-7 0t-8 0',
};
const icon = (name) =>
  `<svg class="icon" aria-hidden="true" viewBox="0 0 24 24"><path d="${symbols[name]}"/></svg>`;
$('#mode span').innerHTML = icon('sun');
$('.search span').innerHTML = icon('find');
const theme = $('#theme');
try {
  theme.value = localStorage.khoTheme || 'light';
} catch {}
function setTheme() {
  document.documentElement.dataset.theme = theme.value;
  try {
    localStorage.khoTheme = theme.value;
  } catch {}
}
theme.onchange = setTheme;
setTheme();
const group = $('#group'),
  level = $('#level'),
  grade = $('#grade'),
  topic = $('#topic'),
  query = $('#query');
groups.forEach((g, i) => group.add(new Option(i + 1 + '. ' + g, i + 1)));
for (let i = 1; i <= 5; i++) level.add(new Option('Mức ' + i, i));
for (const i of [4, 5]) grade.add(new Option('Lớp ' + i, i));
for (const t of new Set(catalog.flatMap((p) => p.topics))) topic.add(new Option(t, t));
const fold = (s) => s.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replaceAll('đ', 'd');
function preview(p) {
  if (p.n && pixarArt[p.id]) {
    const paths = pixarPaths(p);
    const chars = paths.actors
      .map(
        (poses, j) =>
          `<img class="pixar-char" alt="" src="${poses[0]}" style="left:${paths.actors.length > 1 ? 18 + j * 38 : 36}%">`,
      )
      .join('');
    return `<div class="preview"><img class="pixar-bg" alt="" src="${paths.stage}">${chars}</div>`;
  }
  if (p.n)
    return (
      '<div class="preview">' +
      illustrate(p, 0, 0).slice(0, -6) +
      '<g transform="translate(155 96) scale(2.1)">' +
      mascot(p, 1, 0) +
      '</g></svg></div>'
    );
  const i = p.index;
  const coords = [
    [[106, 202]],
    [[240, 180]],
    [[240, 180]],
    [[322, 116]],
    [[240, 180]],
    [[240, 180]],
    [
      [240, 251],
      [240, 142],
    ],
    [
      [110, 196],
      [240, 196],
      [370, 196],
    ],
    [[240, 150]],
    [
      [157, 181],
      [316, 181],
    ],
  ][i];
  const scale = [1.9, 2.35, 2.45, 1.18, 2.2, 2.35, 1.5, 1.25, 2.4, 1.72][i];
  const marks = [
    'M165 226H380V105',
    '',
    '',
    'M320 100H160V260H320V100',
    '',
    '',
    '',
    '',
    'M38 210Q240-47 442 210',
    '',
  ];
  const art =
    scene(i).slice(0, -6) +
    (marks[i]
      ? `<path d="${marks[i]}" stroke="${i === 3 ? '#3281c5' : 'white'}" stroke-width="6" stroke-dasharray="12 9" fill="none"/>`
      : '') +
    coords
      .map(
        ([x, y], j) =>
          `<g transform="translate(${x} ${y}) scale(${scale}) translate(-40 -40)">${arts[i][i === 7 ? 0 : j]}</g>`,
      )
      .join('') +
    '</svg>';
  return '<div class="preview">' + art + '</div>';
}
const meta = (p) =>
  `<div class="meta">${icon('book')} Lớp ${p.grade === 4 ? '4–5' : 5} ${icon('clock')} ${p.time} phút</div>`;
const groupProjects = () => catalog.filter((p) => !group.value || p.index + 1 === +group.value);
function browse() {
  const rows = groupProjects().filter(
    (p) =>
      fold(p.id + ' ' + p.title).includes(fold(query.value.trim())) &&
      (!level.value || p.level === +level.value) &&
      (!grade.value || p.grade <= +grade.value) &&
      (!topic.value || p.topics.includes(topic.value)),
  );
  $('#total').textContent = rows.length + ' dự án';
  $('#reset').hidden = ![query, group, level, grade, topic].some((el) => el.value);
  $('#bundle').innerHTML = icon('down') + (group.value ? 'Tải cả nhóm' : 'Tải tất cả') + ' (.zip)';
  $('#cards').innerHTML =
    rows
      .map(
        (p) =>
          `<a class="card" href="#${p.id}">${preview(p)}<span class="code">${p.id}</span><div class="info"><div class="small">Mức ${p.level} &nbsp; · &nbsp; ${p.topics[0]}</div><h3>${p.title}</h3>${meta(p)}<span class="arrow">${icon('next')}</span></div></a>`,
      )
      .join('') || '<p>Không tìm thấy dự án. Hãy thử xóa bộ lọc.</p>';
}
$('#filters').oninput = browse;
$('#filters').onchange = browse;
$('#reset').onclick = () => {
  for (const el of [query, group, level, grade, topic]) el.value = '';
  browse();
};
browse();
const loading = {};
function ensure(p) {
  if (lessons[p.id]) return loadPixarArt(p).catch(() => {});
  const artReady = loadPixarArt(p).catch(() => {});
  return (loading[p.id] ??= new Promise((resolve, reject) => {
    const script = document.createElement('script');
    script.src = 'data/' + p.id + '.js';
    script.onload = () => (lessons[p.id] ? artReady.then(resolve) : reject());
    script.onerror = () => {
      delete loading[p.id];
      reject();
    };
    document.head.append(script);
  }));
}
const save = (bytes, name) => D1Zip.downloadBlob(new Blob([bytes], { type: 'application/zip' }), name);
$('#bundle').onclick = async function () {
  this.disabled = true;
  const entries = [],
    name = group.value || 'tat-ca';
  try {
    for (const p of groupProjects()) {
      await ensure(p);
      for (const bad of [false, true])
        entries.push({ name: p.id + (bad ? '-tim-loi' : '') + '.sb3', data: pack(p, bad) });
    }
    save(D1Zip.buildZipBytes(entries), 'Scratch-' + name + '.zip');
  } catch {
    alert('Không thể tạo tệp. Kiểm tra thư mục data rồi thử lại.');
  } finally {
    this.disabled = false;
  }
};
const translations = {
  _edge_: 'cạnh',
  _mouse_: 'con trỏ chuột',
  space: 'phím trắng',
  'right arrow': 'mũi tên phải',
  _myself_: 'bản thân tôi',
  COLOR: 'màu',
  floor: 'làm tròn xuống',
  abs: 'giá trị tuyệt đối',
};
const escapeText = (s) => String(s).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
function block([key, ...args], expr = false) {
  if (key === 'var') return '<span class="expr data">' + args[0] + '</span>';
  const [opcode, label, ...slots] = spec[key];
  const text = escapeText(label)
    .replace('⚑', icon('flag'))
    .replace(/%(\d)/g, (_, n) => {
      const value = choose(args[n - 1], false);
      return Array.isArray(value)
        ? block(value, true)
        : '<span class="arg">' + escapeText(translations[value] ?? value) + '</span>';
    });
  const children = slots
    .map((s, i) =>
      s.startsWith('SUBSTACK')
        ? (i > 1 ? 'nếu không' : '') +
          '<div class="inner">' +
          args[i].map((row) => block(row)).join('') +
          '</div>'
        : '',
    )
    .join('');
  const cls =
    (key === 'param' ? 'procedures' : opcode.startsWith('music') ? 'sound' : opcode).split('_')[0] +
    (/^(event_when|control_start|procedures_definition)/.test(opcode) ? ' hat' : '');
  return expr
    ? `<span class="expr ${cls}">${text}</span>`
    : `<div class="block ${cls}">${text}${children}</div>`;
}
function steps(p, l) {
  return l.steps
    .map(([script, from, to, what, check], i) => {
      const [actor, ...rows] = l.scripts[script];
      const location = from
        ? 'Nối dưới “' +
          spec[rows[0][0]][1]
            .replace('%2', rows[0][2] || '')
            .replace('%1', translations[rows[0][1]] || rows[0][1] || 'cờ xanh')
            .replace('⚑', 'cờ xanh') +
          '”'
        : 'Chồng lệnh mới';
      return `<article><div class="small">Bước ${i + 1} / ${l.steps.length} · ${p.actors[actor]} · ${location}</div><p>${what}</p><div class="blocks">${rows
        .slice(from, to)
        .map((row) => block(row))
        .join('')}</div><p class="check"><b>Tự kiểm</b> &nbsp;${check}</p></article>`;
    })
    .join('');
}
const rubric = (l) =>
  `<table><thead><tr><th>Tiêu chí khi chạy</th><th>Tối đa</th><th>Điểm</th></tr></thead><tbody>${l.score.map((s, i) => `<tr><td>${s}</td><td>${[2, 3, 3, 2][i]}</td><td></td></tr>`).join('')}<tr><th>Tổng</th><th>10</th><td></td></tr></tbody></table>`;
const extra = (l) =>
  l.extra
    .map(
      ([title, hint], i) =>
        `<article><div class="small">${i ? 'Khó' : 'Vừa'}</div><h3>${title}</h3><p>Gợi ý · ${hint}</p></article>`,
    )
    .join('');
const tabs = ['Xem dự án', 'Từng bước', 'Tìm lỗi', 'Thử thách', 'Phiếu chấm'];
const detail = $('#detail');
let step = 0;
function present(n) {
  const list = detail.querySelectorAll('article');
  step = Math.max(0, Math.min(n, list.length - 1));
  list.forEach((a, i) => (a.hidden = i !== step));
  $('#prev').disabled = step === 0;
  $('#next').disabled = step === list.length - 1;
  window.scrollTo(0, 0);
}
function exitShow() {
  document.body.classList.remove('show');
  detail.querySelectorAll('article').forEach((a) => (a.hidden = false));
}
document.addEventListener('keydown', (e) => {
  if (!document.body.classList.contains('show')) return;
  if (e.key === 'Escape') exitShow();
  if (e.key === 'ArrowRight') present(step + 1);
  if (e.key === 'ArrowLeft') present(step - 1);
});
function openProject(p) {
  const l = lessons[p.id];
  const tags = `Mức ${p.level} · ${p.topics.join(' · ')}`;
  const title = `${p.id} · ${p.title}`;
  $('#paper').innerHTML =
    `<b>HUỲNH NGỌC HUỆ &nbsp; / &nbsp; PHIẾU THỰC HÀNH SCRATCH</b><h1>${title}</h1><p>${tags} · ${p.time} phút</p><p>Họ và tên ................................................................. Lớp ...........</p><h2>Nhiệm vụ</h2><p>Bấm cờ xanh. ${p.goal}</p><h2>Tìm lỗi</h2><p>Chạy bản tìm lỗi. Ghi điều em quan sát được và cách sửa.</p><div class="lines"></div><h2>Thử thách</h2>${extra(l)}<h2>Phiếu chấm</h2>${rubric(l)}<p>Nhận xét ...............................................................................................</p>`;
  detail.innerHTML = `<div class="bar tools"><a href="#">${icon('back')} Kho dự án</a><button id="print">${icon('print')} In phiếu A4</button></div><div class="heading"><div class="small">Nhóm ${p.index + 1} · ${groups[p.index]}</div><h1>${title}</h1></div><nav>${tabs.map((t) => '<button>' + t + '</button>').join('')}</nav><div id="panel"></div>`;
  $('#print').onclick = () => window.print();
  const buttons = [...detail.querySelectorAll('nav button')];
  function select(i) {
    exitShow();
    buttons.forEach((el, j) => el.setAttribute('aria-pressed', i === j));
    const download = (bad) =>
      `<button class="primary" id="download">${icon('down')} Tải ${bad ? 'bản tìm lỗi' : 'dự án'} (.sb3)</button>`;
    const views = [
      () =>
        `<article class="overview">${preview(p)}<div>${meta(p)}<h2>${tags}</h2><p>Bấm cờ xanh. ${p.goal}</p><p>Mở Scratch, chọn <b>Tập tin → Tải từ máy tính</b> rồi chọn tệp vừa tải.</p>${download(false)}</div></article>`,
      () =>
        `<div class="controls"><button id="project">${icon('screen')} Chiếu từng bước</button><div id="pager"><button id="prev">Trước</button><button id="next">Tiếp</button><button id="exit">Thoát</button></div></div>${steps(p, l)}`,
      () =>
        `<article><h2>Tìm ${l.count || 1} lỗi trong dự án</h2><p>Bấm cờ xanh. ${p.goal}</p><p>So sánh kết quả với phiếu chấm. Sửa từng lỗi rồi chạy lại.</p>${download(true)}<details><summary>Xem đáp án</summary><p>${l.fix}</p></details></article>`,
      () => extra(l),
      () => '<article>' + rubric(l) + '</article>',
    ];
    $('#panel').innerHTML = views[i]();
    if (i === 0 || i === 2)
      $('#download').onclick = () => save(pack(p, i === 2), p.id + (i === 2 ? '-tim-loi' : '') + '.sb3');
    if (i === 1) {
      $('#project').onclick = () => {
        document.body.classList.add('show');
        present(0);
      };
      $('#prev').onclick = () => present(step - 1);
      $('#next').onclick = () => present(step + 1);
      $('#exit').onclick = exitShow;
    }
  }
  buttons.forEach((el, i) => (el.onclick = () => select(i)));
  select(0);
}
let scrollHome = 0;
async function route() {
  exitShow();
  const p = catalog.find((item) => item.id === location.hash.slice(1));
  if (p && !$('#home').hidden) scrollHome = scrollY;
  $('#home').hidden = !!p;
  detail.hidden = !p;
  document.title = (p ? p.title + ' · ' : '') + 'Kho dự án Scratch';
  window.scrollTo(0, p ? 0 : scrollHome);
  if (!p) return;
  detail.innerHTML = '<a href="#">Kho dự án</a> · Đang mở…';
  try {
    await ensure(p);
    if (location.hash === '#' + p.id) openProject(p);
  } catch (e) {
    console.error(e);
    detail.innerHTML = '<a href="#">Kho dự án</a> · Không mở được dữ liệu ' + p.id;
  }
}
window.onhashchange = route;
route();
