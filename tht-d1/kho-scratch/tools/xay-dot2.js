// Sinh bài Đợt 2: dữ liệu, vật thể tạm, danh mục. Không đụng 100 bài cũ.
// Chạy: node tools/xay-dot2.js
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.join(__dirname, '..');
process.chdir(root);
vm.runInThisContext(fs.readFileSync('generator.js', 'utf8') + '\nglobalThis.__compile = compile;\n');

const LOT = 'S011 S017 S024 S033 S043 S061 S067 S074 S083 S093'.split(' ');
const bounds = { 1: [8, 15], 2: [15, 28], 3: [25, 45], 4: [40, 75], 5: [60, 120] };
const scale = { 1: [4, 18], 2: [4, 25], 3: [5, 35], 4: [5, 45], 5: [5, 60] };

const standInSpec = {
  bong: [72, 72, 'Bóng', '#ff8a5b', '#ffd23a', 'Tròn', 'Nảy'],
  la: [96, 52, 'Lá sen', '#3cb371', '#1b7a4a', 'Nổi', 'Dấu chân'],
  nuoc: [48, 64, 'Giọt nước', '#4fc3f7', '#0277bd', 'Trong', 'Ngấm'],
  hoa: [80, 80, 'Hoa', '#ff8fab', '#e53935', 'Nụ', 'Nở'],
  sach: [70, 90, 'Sách', '#a1887f', '#5d4037', 'Đóng', 'Mở'],
};

function svgPose(code, w, h, label, color, pose) {
  const id = code + pose;
  return (
    `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">` +
    `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">` +
    `<stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="${color}"/></linearGradient></defs>` +
    `<rect x="1" y="1" width="${w - 2}" height="${h - 2}" rx="8" fill="url(#${id})" stroke="#253959" stroke-width="3"/>` +
    `<circle cx="${w / 2}" cy="${h / 2}" r="${Math.max(6, Math.round(Math.min(w, h) / 6))}" fill="${pose === 'a' ? '#253959' : '#fff8e8'}"/>` +
    `<text x="${w / 2}" y="${h - 6}" text-anchor="middle" font-size="10" font-family="sans-serif" fill="#253959">${label}</text>` +
    `</svg>`
  );
}

function standIn(code) {
  const [w, h, label, c1, c2] = standInSpec[code];
  return {
    w,
    h,
    poses: [svgPose(code, w, h, label, c1, 'a'), svgPose(code, w, h, label, c2, 'b')],
  };
}

function num(v) {
  const n = Number(v);
  return Number.isFinite(n) ? n : 0;
}
function scratchEq(a, b) {
  if (a === b) return true;
  const na = Number(a);
  const nb = Number(b);
  if (a !== '' && b !== '' && Number.isFinite(na) && Number.isFinite(nb)) return na === nb;
  return String(a) === String(b);
}
function truth(v) {
  return !(v === false || v === 0 || v === '' || v == null);
}

function evalExpr(state, v) {
  if (!Array.isArray(v)) return v;
  const [op, a, b] = v;
  if (op === 'var') return state.vars[a] ?? 0;
  if (op === 'mx') return 100;
  if (op === 'my') return 60;
  if (op === 'pos') return state.x[state.actor];
  if (op === 'height') return state.y[state.actor];
  if (op === 'math') return Math.abs(num(evalExpr(state, b)));
  if (op === 'item') return state.lists[b][num(evalExpr(state, a)) - 1];
  if (op === 'length') return state.lists[a].length;
  if (op === '+') return num(evalExpr(state, a)) + num(evalExpr(state, b));
  if (op === '-') return num(evalExpr(state, a)) - num(evalExpr(state, b));
  if (op === '>') return num(evalExpr(state, a)) > num(evalExpr(state, b));
  if (op === '<') return num(evalExpr(state, a)) < num(evalExpr(state, b));
  if (op === '=') return scratchEq(evalExpr(state, a), evalExpr(state, b));
  if (op === 'hoặc') return truth(evalExpr(state, a)) || truth(evalExpr(state, b));
  if (op === 'join') return String(evalExpr(state, a)) + String(evalExpr(state, b));
  throw new Error('Biểu thức lạ ' + op);
}

function runRows(state, actor, rows) {
  const prev = state.actor;
  state.actor = actor;
  for (const row of rows) runBlock(state, row);
  state.actor = prev;
}
function runReceivers(state, message) {
  for (const [actor, hat, ...rows] of state.scripts)
    if (hat[0] === 'receive' && hat[1] === message) runRows(state, actor, rows);
}
function runBlock(state, row) {
  const [op, a, b, c] = row;
  if (op === 'set') state.vars[a] = evalExpr(state, b);
  else if (op === 'add') state.vars[a] = num(state.vars[a]) + num(evalExpr(state, b));
  else if (op === 'dx') state.x[state.actor] += num(evalExpr(state, a));
  else if (op === 'dy') state.y[state.actor] += num(evalExpr(state, a));
  else if (op === 'go') {
    state.x[state.actor] = num(evalExpr(state, a));
    state.y[state.actor] = num(evalExpr(state, b));
  } else if (op === 'say') state.say = String(evalExpr(state, a));
  else if (op === 'wear') state.wear[state.actor] = { Một: 1, Hai: 2, Ba: 3 }[a];
  else if (op === 'back') state.back = a === 'Đêm' ? 2 : 1;
  else if (op === 'size') state.size[state.actor] = num(evalExpr(state, a));
  else if (op === 'send') runReceivers(state, a);
  else if (op === 'if') {
    if (truth(evalExpr(state, a))) runRows(state, state.actor, b);
  } else if (op === 'either') {
    if (truth(evalExpr(state, a))) runRows(state, state.actor, b);
    else runRows(state, state.actor, c);
  } else if (op === 'repeat') {
    const n = num(evalExpr(state, a));
    for (let i = 0; i < n; i++) runRows(state, state.actor, b);
  } else if (op === 'wipe') state.lists[a] = [];
  else if (op === 'push') state.lists[b].push(evalExpr(state, a));
  else throw new Error('Lệnh lạ ' + op);
}

function fresh(lesson) {
  const n = lesson.positions.length;
  return {
    scripts: lesson.scripts,
    actor: 0,
    x: lesson.positions.map((p) => p[0]),
    y: lesson.positions.map((p) => p[1]),
    wear: Array(n).fill(1),
    size: lesson.sizes.slice(),
    back: 1,
    say: '',
    vars: Object.fromEntries(lesson.vars.map((k) => [k, 0])),
    lists: Object.fromEntries(Object.entries(lesson.lists || {}).map(([k, v]) => [k, v.slice()])),
  };
}
function snapshot(state, lesson) {
  const out = {
    x: state.x[0],
    y: state.y[0],
    wear: state.wear[0],
    back: state.back,
    say: state.say,
    list: (state.lists.Dãy || []).join(','),
    startX: state.startX,
  };
  for (const k of lesson.vars) out[k] = state.vars[k];
  return out;
}
function play(lesson, scripts = lesson.scripts) {
  const state = fresh(lesson);
  state.scripts = scripts;
  const flags = scripts.filter((s) => s[1][0] === 'flag');
  const clicks = scripts.filter((s) => s[1][0] === 'click' && s[0] === 0);
  const runHat = (rows) => rows.forEach((s) => runRows(state, s[0], s.slice(2)));
  const once = () => {
    runHat(flags);
    state.startX = state.x[0];
    for (let i = 0; i < 2; i++) runHat(clicks);
    return snapshot(state, lesson);
  };
  const first = once();
  const second = once();
  return { state, first, second };
}
function distort(scripts, bugs) {
  const copy = JSON.parse(JSON.stringify(scripts));
  for (const { path: at, kind, wrong } of [...bugs].reverse()) {
    const parent = at.slice(0, -1).reduce((a, i) => a[i], copy);
    const i = at.at(-1);
    if (kind === 'omit') parent.splice(i, 1);
    else parent[i] = wrong;
  }
  return copy;
}
function findPath(node, pred, here = []) {
  if (Array.isArray(node) && typeof node[0] === 'string' && pred(node)) return here;
  if (!Array.isArray(node)) return null;
  for (let i = 0; i < node.length; i++) {
    const hit = findPath(node[i], pred, here.concat(i));
    if (hit) return hit;
  }
  return null;
}
function blockCount(scripts) {
  const actors = new Set(scripts.map((s) => s[0]));
  let n = 0;
  for (const actor of actors) {
    const blocks = globalThis.__compile(scripts, actor, false, {});
    n += Object.values(blocks).filter((b) => !b.shadow).length;
  }
  return n;
}

function gate(leaf, body) {
  return [
    'either',
    ['>', ['math', 'abs', ['-', leaf, ['var', 'Chỗ']]], ['var', 'Bước']],
    [['say', 'Quá xa']],
    body,
  ];
}
function rise(dy) {
  return [
    ['dy', dy],
    ['if', ['>', ['height'], ['var', 'Cao']], [['set', 'Cao', ['height']]]],
  ];
}
function dayMark() {
  return [
    ['add', 'Ngày', 1],
    ['add', 'Cao', 2],
    ['push', ['var', 'Cao'], 'Dãy'],
    ['if', ['=', ['var', 'Cao'], ['var', 'Mốc']], [['set', 'Nụ', ['var', 'Ngày']], ['wear', 'Hai']]],
  ];
}

const lessons = [
  {
    id: 'S011',
    pixar: [['tho', 'rua', '@co'], 'san-truong'],
    actors: ['Thỏ', 'Rùa', 'Cờ đỉnh'],
    positions: [[-40, 0], [-150, -30], [70, 40]],
    sizes: [36, 36, 80],
    layers: [3, 2, 1],
    vars: ['Khóa'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Thỏ một lần. Thỏ đi ngang đúng 50, bằng chiều dài lá cờ, rồi báo Rùa.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['go', -40, 0], ['say', 'Sân đã sẵn']],
      [0, ['click'], ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['dx', 50], ['send', 'Xong']]]],
      [1, ['receive', 'Xong'], ['wear', 'Hai'], ['say', 'Giơ cờ']],
      [2, ['flag'], ['go', 70, 40]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'dx' && r[1] === 50),
      kind: 'variable',
      wrong: ['dx', 30],
    }),
    expect: { x: 10, startX: -40, Khóa: 1, say: 'Giơ cờ' },
    criteria: [
      'Thỏ đi ngang đúng một đoạn',
      'Rùa đổi dáng khi nhận tin',
      'Cờ đứng yên ở đích',
      'Bước đầu · đo nửa lá cờ',
      'Rút quãng đi còn một nửa rồi xem Rùa có còn giơ cờ.',
    ],
    hint: 'Đo nửa lá cờ:Rút 50 còn 25 rồi chạy lại.',
  },
  {
    id: 'S017',
    pixar: [['@bong', 'ban-nho', 'ban-dong-hanh'], 'san-choi'],
    actors: ['Bóng', 'Bạn nhỏ', 'Bạn đồng hành'],
    positions: [[-80, 20], [30, -40], [100, 20]],
    sizes: [80, 36, 36],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Đà', 'Quãng'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm bóng. Đà là khoảng từ chỗ xuất phát tới bạn đứng ở x 100, rồi cắt còn tối đa 150. Đủ xa thì bạn bắt, gần quá thì báo dừng non.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['go', -80, 20], ['say', 'Sân chơi sẵn']],
      [
        0,
        ['click'],
        [
          'if',
          ['=', ['var', 'Khóa'], 0],
          [
            ['set', 'Khóa', 1],
            ['set', 'Đà', ['math', 'abs', ['-', 100, -80]]],
            ['set', 'Quãng', ['var', 'Đà']],
            ['if', ['>', ['var', 'Quãng'], 150], [['set', 'Quãng', 150]]],
            ['dx', ['var', 'Quãng']],
            ['either', ['<', ['pos'], 60], [['say', 'Dừng non']], [['send', 'Bắt']]],
          ],
        ],
      ],
      [2, ['receive', 'Bắt'], ['wear', 'Hai'], ['say', 'Bắt được']],
      [1, ['receive', 'Bắt'], ['wear', 'Hai']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Quãng' && r[2] === 150),
      kind: 'variable',
      wrong: ['set', 'Quãng', 40],
    }),
    expect: { x: 70, startX: -80, Đà: 180, Quãng: 150, say: 'Bắt được' },
    criteria: [
      'Đà lấy từ chỗ bạn đứng',
      'Quãng không vượt trần 150',
      'Bạn bắt khi bóng tới gần',
      'Lăn về bạn · hạ trần đà',
      'Hạ trần còn 40 để thấy bóng dừng non.',
    ],
    hint: 'Hạ trần đà:Đổi 150 thành 40 rồi xem lời dừng non.',
  },
  {
    id: 'S024',
    pixar: [['ech', 'ca', '@la'], 'ao-sen'],
    actors: ['Ếch', 'Cá', 'Lá sen'],
    positions: [[-100, 10], [150, -50], [80, 10]],
    sizes: [36, 36, 90],
    layers: [3, 1, 2],
    vars: ['Khóa', 'Chỗ', 'Lá', 'Bước'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Ếch. Mỗi lá chỉ tới được nếu cách chỗ đứng không quá một bước 60. Đủ ba lá thì Cá báo và lá cuối giữ dấu chân.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Chỗ', -100], ['set', 'Lá', 0], ['set', 'Bước', 60], ['go', -100, 10], ['say', 'Ao đã sẵn']],
      [
        0,
        ['click'],
        [
          'if',
          ['=', ['var', 'Khóa'], 0],
          [
            ['set', 'Khóa', 1],
            gate(-40, [
              ['go', -40, 10],
              ['set', 'Chỗ', -40],
              ['add', 'Lá', 1],
              gate(20, [
                ['go', 20, 10],
                ['set', 'Chỗ', 20],
                ['add', 'Lá', 1],
                gate(80, [
                  ['go', 80, 10],
                  ['set', 'Chỗ', 80],
                  ['add', 'Lá', 1],
                  ['send', 'Dấu'],
                ]),
              ]),
            ]),
          ],
        ],
      ],
      [1, ['receive', 'Dấu'], ['say', 'Đủ lá']],
      [2, ['receive', 'Dấu'], ['wear', 'Hai']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Bước' && r[2] === 60),
      kind: 'variable',
      wrong: ['set', 'Bước', 50],
    }),
    expect: { x: 80, startX: -100, Lá: 3, Chỗ: 80, say: 'Đủ lá' },
    criteria: [
      'Ếch chỉ nhảy trong tầm một bước',
      'Ba lá được tính đủ',
      'Lá cuối giữ dấu chân',
      'Bước qua ao · rút tầm nhảy',
      'Đổi bước 60 thành 50 để Ếch chịu dừng ở bờ.',
    ],
    hint: 'Rút tầm nhảy:Đổi 60 thành 50 rồi xem Ếch còn sang lá không.',
  },
  {
    id: 'S033',
    pixar: [['@bong', 'ban-nho', 'ban-dong-hanh', 'the-so'], 'san-choi'],
    actors: ['Bóng', 'Bạn nhỏ', 'Bạn đồng hành', 'Thẻ số'],
    positions: [[-20, 0], [80, -40], [140, 20], [-160, 90]],
    sizes: [80, 36, 36, 36],
    layers: [4, 2, 3, 1],
    vars: ['Khóa', 'Cao', 'Đỉnh'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm bóng. Đỉnh cần tới là 60. Bóng lên ba nấc rồi xuống đủ ba nấc. Thẻ giữ độ cao lớn nhất và so với đỉnh.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Cao', 0], ['go', -20, 0], ['say', 'Sân chơi sẵn']],
      [
        0,
        ['click'],
        [
          'if',
          ['=', ['var', 'Khóa'], 0],
          [
            ['set', 'Khóa', 1],
            ['set', 'Đỉnh', 60],
            ...rise(20),
            ...rise(20),
            ...rise(20),
            ['dy', -20],
            ['dy', -20],
            ['dy', -20],
            ['either', ['=', ['var', 'Cao'], ['var', 'Đỉnh']], [['say', 'Cao 60']], [['say', 'Chưa tới']]],
            ['send', 'Đo'],
          ],
        ],
      ],
      [3, ['receive', 'Đo'], ['wear', 'Hai']],
      [1, ['receive', 'Đo'], ['wear', 'Hai']],
      [2, ['flag'], ['go', 140, 20]],
    ],
  },
];

lessons[3].bug = (scripts) => ({
  path: findPath(scripts, (r) => r[0] === 'dy' && r[1] === 20),
  kind: 'variable',
  wrong: ['dy', 10],
});
lessons[3].expect = { y: 0, startX: -20, Cao: 60, Đỉnh: 60, say: 'Cao 60' };
lessons[3].criteria = [
  'Bóng đi lên rồi trở lại độ cao đầu',
  'Cao lưu mức lớn nhất',
  'Lời thoại khớp đỉnh 60',
  'Cú chuyền cao · hụt một nấc',
  'Hạ nấc đầu còn 10 để độ cao không chạm đỉnh.',
];
lessons[3].hint = 'Hụt một nấc:Đổi nấc đầu từ 20 thành 10.';

lessons.push(
  {
    id: 'S043',
    pixar: [['tho', 'rua', 'the-so', 'dong-ho', '@co'], 'san-truong'],
    actors: ['Thỏ', 'Rùa', 'Thẻ số', 'Đồng hồ', 'Cờ đỉnh'],
    positions: [[0, 0], [-160, -40], [-160, 90], [150, 90], [170, 20]],
    sizes: [36, 36, 36, 36, 80],
    layers: [5, 3, 2, 4, 1],
    vars: ['Ngắn', 'Giờ', 'Khóa', 'Bước', 'Chọn', 'Vế'],
    hiddenVars: ['Khóa', 'Bước', 'Chọn', 'Vế'],
    lists: { Dãy: [] },
    guide: 'Bấm Thỏ sau khi đặt con trỏ. Thỏ thử đường 30-60-90 và đường năm bước 20. Ô mỗi đường không lặp. Giữ đường ít bước rồi phát lại đúng đường đó.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Ngắn', 99], ['set', 'Bước', 0], ['set', 'Chọn', 0], ['go', 0, 0], ['wipe', 'Dãy'], ['say', 'Sân đã sẵn']],
      [0, ['click'], ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Tìm']]]],
      [4, ['flag'], ['go', 170, 20]],
      [
        0,
        ['receive', 'Tìm'],
        ['go', 0, 0],
        ['set', 'Bước', 0],
        ['dx', 30],
        ['add', 'Bước', 1],
        ['dx', 30],
        ['add', 'Bước', 1],
        ['dx', 30],
        ['add', 'Bước', 1],
        ['if', ['>', ['pos'], 89], [['if', ['<', ['var', 'Bước'], ['var', 'Ngắn']], [['set', 'Ngắn', ['var', 'Bước']], ['set', 'Chọn', 1]]]]],
        ['go', 0, 0],
        ['set', 'Bước', 0],
        ['repeat', 5, [['dx', 20], ['add', 'Bước', 1]]],
        ['if', ['>', ['pos'], 89], [['if', ['<', ['var', 'Bước'], ['var', 'Ngắn']], [['set', 'Ngắn', ['var', 'Bước']], ['set', 'Chọn', 2]]]]],
        ['go', 0, 0],
        ['wipe', 'Dãy'],
        ['set', 'Bước', 0],
        ['if', ['=', ['var', 'Chọn'], 1], [['set', 'Vế', 30]]],
        ['if', ['=', ['var', 'Chọn'], 2], [['set', 'Vế', 20]]],
        ['repeat', ['var', 'Ngắn'], [['dx', ['var', 'Vế']], ['add', 'Bước', 1], ['push', ['pos'], 'Dãy']]],
        ['either', ['=', ['var', 'Ngắn'], 3], [['say', 'Ngắn 3']], [['say', 'Ngắn 5']]],
        ['send', 'Xong'],
      ],
      [1, ['receive', 'Xong'], ['wear', 'Hai']],
      [2, ['receive', 'Xong'], ['wear', 'Hai']],
      [3, ['receive', 'Xong'], ['set', 'Giờ', ['var', 'Ngắn']]],
    ],
    bug: (scripts) => {
      let n = 0;
      return {
        path: findPath(scripts, (r) => r[0] === 'dx' && r[1] === 30 && ++n === 3),
        kind: 'variable',
        wrong: ['dx', 10],
      };
    },
    expect: { x: 90, startX: 0, Ngắn: 3, Giờ: 3, say: 'Ngắn 3', list: '30,60,90' },
    criteria: [
      'Đường tới đích được giữ lại',
      'Đường dài hơn bị bỏ',
      'Phát lại đúng số bước ngắn',
      'Đường ngắn nhất · gãy bước cuối',
      'Đổi bước cuối thành 10.',
    ],
    hint: 'Gãy bước cuối:Đổi bước thứ ba thành 10.',
    printBreak: { 3: 10 },
  },
  {
    id: 'S061',
    pixar: [['mam-cay', 'ong', '@nuoc', '@hoa'], 'khu-vuon'],
    actors: ['Mầm cây', 'Ong', 'Giọt nước', 'Hoa'],
    positions: [[-20, -30], [110, 50], [-110, 70], [60, -20]],
    sizes: [36, 36, 80, 80],
    layers: [4, 3, 2, 1],
    vars: ['Khóa'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm giọt trên Mầm. Mầm đổi dáng sau khi nước ngấm, Ong đọc lời và Hoa hé.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['say', 'Chờ giọt']],
      [0, ['click'], ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['wear', 'Hai'], ['send', 'Nở']]]],
      [1, ['receive', 'Nở'], ['say', 'Hoa hé']],
      [2, ['receive', 'Nở'], ['wear', 'Hai']],
      [3, ['receive', 'Nở'], ['wear', 'Hai']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'wear' && r[1] === 'Hai'),
      kind: 'variable',
      wrong: ['wear', 'Một'],
    }),
    expect: { wear: 2, Khóa: 1, say: 'Hoa hé' },
    criteria: [
      'Mầm đổi dáng khi ngấm nước',
      'Ong đọc một lời',
      'Hoa hé cùng lúc',
      'Sau cơn mưa · giữ dáng cũ',
      'Để Mầm ở dáng Một rồi xem Hoa còn hé không.',
    ],
    hint: 'Giữ dáng cũ:Đổi dáng Mầm từ Hai về Một.',
  },
  {
    id: 'S067',
    pixar: [['den', 'cu', '@dem'], 'thanh-pho-dem'],
    actors: ['Đèn', 'Cú', 'Cửa trăng'],
    positions: [[-40, 10], [90, 40], [160, 10]],
    sizes: [36, 36, 55],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Lời'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Đèn một lần. Cảnh chuyển đêm, Đèn tắt dáng và Cửa trăng mở. Lần bấm thứ hai không cộng thêm lời.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Lời', 0], ['back', 'Ngày'], ['go', -40, 10], ['say', 'Đêm chưa tắt']],
      [
        0,
        ['click'],
        ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['back', 'Đêm'], ['wear', 'Hai'], ['add', 'Lời', 1], ['send', 'Im']]],
      ],
      [1, ['receive', 'Im'], ['say', 'Chúc ngủ ngon']],
      [2, ['receive', 'Im'], ['wear', 'Hai']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Khóa' && r[2] === 1),
      kind: 'omit',
    }),
    expect: { back: 2, Lời: 1, Khóa: 1, say: 'Chúc ngủ ngon' },
    criteria: [
      'Phông chuyển sang đêm',
      'Chỉ một lời được cộng',
      'Cửa trăng mở theo đèn',
      'Đêm yên · bấm trùng cộng lời',
      'Bỏ chốt khóa để lần bấm thứ hai cộng thêm lời.',
    ],
    hint: 'Bấm trùng cộng lời:Bỏ khối đặt Khóa thành 1.',
  },
  {
    id: 'S074',
    pixar: [['chim-se', 'buom', '@moc'], 'dong-co'],
    actors: ['Chim sẻ', 'Bướm', 'Mốc vàng'],
    positions: [[-50, 40], [70, -20], [0, -10]],
    sizes: [36, 36, 130],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Cỡ', 'Gần', 'Mốc', 'Lệch'],
    hiddenVars: ['Khóa', 'Lệch'],
    guide: 'Bấm Chim sẻ. Đường chân trời ở mức 60. Bạn đứng cao hơn thì nhỏ hơn. Hai bạn ngang hàng thì cùng cỡ.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Cỡ', 0], ['set', 'Gần', 0], ['go', -50, 40], ['say', 'Đồng cỏ sẵn']],
      [
        0,
        ['click'],
        [
          'if',
          ['=', ['var', 'Khóa'], 0],
          [
            ['set', 'Khóa', 1],
            ['set', 'Mốc', 60],
            ['set', 'Lệch', 40],
            ['go', -50, ['+', ['var', 'Mốc'], ['var', 'Lệch']]],
            ['set', 'Cỡ', ['-', 100, ['-', ['height'], ['var', 'Mốc']]]],
            ['size', ['var', 'Cỡ']],
            ['send', 'Gần'],
            ['either', ['<', ['var', 'Cỡ'], ['var', 'Gần']], [['say', 'Xa nhỏ hơn']], [['say', 'Ngang hàng']]],
          ],
        ],
      ],
      [
        1,
        ['receive', 'Gần'],
        ['go', 70, ['-', ['var', 'Mốc'], ['var', 'Lệch']]],
        ['set', 'Gần', ['-', 100, ['-', ['height'], ['var', 'Mốc']]]],
        ['if', ['>', ['var', 'Gần'], 100], [['set', 'Gần', 100]]],
        ['size', ['var', 'Gần']],
      ],
      [2, ['flag'], ['go', 0, -10], ['say', 'Chân trời']],
      [2, ['receive', 'Gần'], ['go', 0, ['var', 'Mốc']]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Lệch' && r[2] === 40),
      kind: 'variable',
      wrong: ['set', 'Lệch', 0],
    }),
    expect: { y: 100, startX: -50, Cỡ: 60, Gần: 100, say: 'Xa nhỏ hơn' },
    criteria: [
      'Chim sẻ đứng cao hơn đường chân trời',
      'Cỡ giảm theo độ cao',
      'Bướm ở gần giữ cỡ lớn',
      'Xa và gần · kéo về cùng hàng',
      'Đưa độ lệch về 0 để hai bạn ngang hàng và cùng cỡ.',
    ],
    hint: 'Kéo về cùng hàng:Đổi độ lệch 40 thành 0.',
  },
  {
    id: 'S083',
    pixar: [['den', 'cu', 'ban-nho', '@sach'], 'thu-vien'],
    actors: ['Đèn', 'Cú', 'Bạn nhỏ', 'Sách'],
    positions: [[-80, 30], [40, 50], [130, -20], [-10, -40]],
    sizes: [36, 36, 36, 80],
    layers: [4, 3, 2, 1],
    vars: ['Khóa', 'Chỗ', 'Dòng', 'Sẵn'],
    hiddenVars: ['Khóa', 'Sẵn'],
    lists: { Dãy: ['Mưa', 'Nắng', 'Gió'] },
    guide: 'Bấm Đèn một lần. Sách mở đúng một dòng rồi Đèn tắt nhưng giữ chỗ. Lần bấm sau không nhảy sang dòng kế.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Chỗ', 0], ['wear', 'Một'], ['go', -80, 30], ['say', 'Đèn còn tắt']],
      [
        0,
        ['click'],
        [
          'if',
          ['=', ['var', 'Khóa'], 0],
          [
            ['set', 'Khóa', 1],
            ['wear', 'Hai'],
            ['set', 'Sẵn', ['length', 'Dãy']],
            ['either', ['=', ['item', 1, 'Dãy'], 'Mưa'], [['set', 'Dòng', 'Mưa']], [['set', 'Dòng', 'Thiếu']]],
            ['either', ['=', ['item', 2, 'Dãy'], 'Nắng'], [['set', 'Sẵn', 2]], [['set', 'Sẵn', 0]]],
            ['either', ['=', ['item', 3, 'Dãy'], 'Gió'], [['set', 'Sẵn', 3]], [['set', 'Sẵn', 0]]],
            ['add', 'Chỗ', 1],
            ['set', 'Dòng', ['item', ['var', 'Chỗ'], 'Dãy']],
            ['say', ['var', 'Dòng']],
            ['wear', 'Một'],
            ['send', 'Đọc'],
          ],
        ],
      ],
      [1, ['receive', 'Đọc'], ['say', ['var', 'Dòng']]],
      [2, ['receive', 'Đọc'], ['wear', 'Hai']],
      [3, ['flag'], ['wear', 'Một']],
      [3, ['receive', 'Đọc'], ['wear', 'Hai']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Khóa' && r[2] === 1),
      kind: 'omit',
    }),
    expect: { Chỗ: 1, Khóa: 1, Dòng: 'Mưa', say: 'Mưa', wear: 1 },
    criteria: [
      'Chỉ đọc dòng đang dở',
      'Tắt đèn vẫn giữ chỗ',
      'Cú nhắc lại đúng dòng',
      'Chuyện dưới đèn · mất chốt chỗ',
      'Bỏ chốt khóa để lần bấm thứ hai nhảy sang dòng Nắng.',
    ],
    hint: 'Mất chốt chỗ:Bỏ khối đặt Khóa thành 1.',
  },
  {
    id: 'S093',
    pixar: [['mam-cay', 'ban-nho', 'dong-ho', 'the-so', '@sach'], 'trang-trai'],
    actors: ['Mầm cây', 'Bạn nhỏ', 'Đồng hồ', 'Thẻ số', 'Sách'],
    positions: [[-40, -20], [90, -40], [160, 80], [-160, 80], [20, -60]],
    sizes: [36, 36, 36, 36, 80],
    layers: [5, 3, 2, 4, 1],
    vars: ['Khóa', 'Ngày', 'Cao', 'Nụ', 'Giờ', 'Số', 'Mốc'],
    hiddenVars: ['Khóa', 'Mốc'],
    lists: { Dãy: [] },
    guide: 'Bấm Mầm để ghi năm ngày. Mỗi ngày cao thêm 2. Qua mốc 6 thì đổi dáng nụ, ghi vào sổ rồi lật về nụ và đọc đúng ngày ra nụ đầu.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Ngày', 0], ['set', 'Cao', 0], ['set', 'Nụ', 0], ['set', 'Mốc', 6], ['wipe', 'Dãy'], ['go', -40, -20], ['say', 'Vườn đã sẵn']],
      [0, ['click'], ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Ngày']]]],
      [
        0,
        ['receive', 'Ngày'],
        ...dayMark(),
        ...dayMark(),
        ...dayMark(),
        ...dayMark(),
        ...dayMark(),
        ['wear', 'Một'],
        ['say', ['join', 'Nụ ngày ', ['var', 'Nụ']]],
        ['send', 'Ghi'],
      ],
      [1, ['receive', 'Ghi'], ['wear', 'Hai']],
      [2, ['receive', 'Ghi'], ['set', 'Giờ', ['var', 'Ngày']]],
      [3, ['receive', 'Ghi'], ['set', 'Số', ['var', 'Cao']]],
      [4, ['receive', 'Ghi'], ['wear', 'Hai']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Mốc' && r[2] === 6),
      kind: 'variable',
      wrong: ['set', 'Mốc', 8],
    }),
    expect: { Ngày: 5, Cao: 10, Nụ: 3, Giờ: 5, Số: 10, say: 'Nụ ngày 3', wear: 1, list: '2,4,6,8,10' },
    criteria: [
      'Năm ngày đều được ghi',
      'Nụ đầu rơi đúng ngày qua mốc',
      'Lật về dáng nụ sau khi lưu',
      'Nhật ký lớn lên · dời mốc nụ',
      'Đổi mốc thành 8.',
    ],
    hint: 'Dời mốc nụ:Đổi Mốc từ 6 thành 8.',
    printBreak: { 2: 9 },
  },
);

function planRows() {
  return Object.fromEntries(
    fs
      .readFileSync('KE_HOACH_500.md', 'utf8')
      .split('\n')
      .filter((s) => s.startsWith('| S'))
      .map((line) => {
        const c = line.split('|').slice(1, -1).map((s) => s.trim());
        return [c[0], c];
      }),
  );
}
function labelsOf(text) {
  if (text === '—') return [];
  return text.split(', ').map((s) => s.replace(/ (?:\([^)]+\)|\[dự kiến [a-z0-9-]+\])$/, ''));
}
function codesOf(text) {
  return [...text.matchAll(/\(([a-z0-9-]+)\)|\[dự kiến ([a-z0-9-]+)\]/g)].map((m) => '@' + (m[1] || m[2]));
}

const castExtra = {
  S033: ['Thẻ số'],
  S043: ['Thẻ số', 'Đồng hồ'],
  S083: ['Bạn nhỏ'],
  S093: ['Đồng hồ', 'Thẻ số'],
};

function patchPlan() {
  const lines = fs.readFileSync('KE_HOACH_500.md', 'utf8').split('\n');
  for (const [id, extras] of Object.entries(castExtra)) {
    if (!LOT.includes(id)) continue;
    const i = lines.findIndex((l) => l.startsWith('| ' + id + ' |'));
    const cells = lines[i].split('|');
    let cast = cells[6].trim().split(', ').filter(Boolean);
    for (const name of extras) if (!cast.includes(name)) cast.push(name);
    cells[6] = ' ' + cast.join(', ') + ' ';
    lines[i] = cells.join('|');
  }
  fs.writeFileSync('KE_HOACH_500.md', lines.join('\n'));
}

function checkLesson(lesson) {
  const bugs = [lesson.bug(lesson.scripts)];
  if (!bugs[0].path) throw new Error(lesson.id + ' không thấy chỗ cài lỗi');
  const count = blockCount(lesson.scripts);
  const [min, max] = bounds[lesson.level || 0] || [];
  const row = planRows()[lesson.id];
  lesson.level = +row[3];
  const [lo, hi] = bounds[lesson.level];
  if (count < lo || count > hi) throw new Error(lesson.id + ' có ' + count + ' khối, cần ' + lo + '–' + hi);
  const names = [...row[5].split(', '), ...labelsOf(row[6])].sort();
  const got = lesson.actors.slice().sort();
  if (JSON.stringify(names) !== JSON.stringify(got))
    throw new Error(lesson.id + ' tên ' + got.join(', ') + ' khác kế hoạch ' + names.join(', '));
  const codes = codesOf(row[6]);
  const have = lesson.pixar[0].filter((n) => n.startsWith('@'));
  if (JSON.stringify(codes) !== JSON.stringify(have))
    throw new Error(lesson.id + ' mã vật thể ' + have.join(', ') + ' khác ' + codes.join(', '));
  if (lesson.scripts.length < 4 || lesson.scripts.length > 10)
    throw new Error(lesson.id + ' có ' + lesson.scripts.length + ' chồng lệnh');
  const { first, second } = play(lesson);
  for (const [k, v] of Object.entries(lesson.expect)) {
    if (String(first[k]) !== String(v) || String(second[k]) !== String(v))
      throw new Error(lesson.id + ' ' + k + ' được ' + first[k] + ' / ' + second[k] + ' muốn ' + v);
  }
  const broken = play(lesson, distort(lesson.scripts, bugs)).first;
  const changed = Object.keys(lesson.expect).filter((k) => String(broken[k]) !== String(lesson.expect[k]));
  if (!changed.length) throw new Error(lesson.id + ' lỗi cài sẵn không đổi kết quả');
  lesson._count = count;
  lesson._bugs = bugs;
  lesson._changed = changed;
  return count;
}

function emit() {
  patchPlan();
  for (const lesson of lessons) {
    if (!LOT.includes(lesson.id)) continue;
    checkLesson(lesson);
  }
  const used = new Set();
  for (const lesson of lessons) if (LOT.includes(lesson.id)) for (const name of lesson.pixar[0]) if (name.startsWith('@') && standInSpec[name.slice(1)]) used.add(name.slice(1));
  fs.mkdirSync('do-hoa/pixar3d/dot-2', { recursive: true });
  const standIns = {};
  for (const code of [...used].sort()) {
    const made = standIn(code);
    standIns['@' + code] = made;
    made.poses.forEach((text, i) => fs.writeFileSync('do-hoa/pixar3d/dot-2/' + code + '-' + (i + 1) + '.svg', text));
  }
  const rows = planRows();
  const catalog = [];
  const criteria = {};
  const art = {};
  for (const lesson of lessons) {
    if (!LOT.includes(lesson.id)) continue;
    const row = rows[lesson.id];
    const [grade, time] = scale[+row[3]];
    catalog.push({
      id: lesson.id,
      index: +row[2] - 1,
      n: 11,
      batch: 2,
      title: row[1],
      level: +row[3],
      grade,
      time,
      topics: row[7].split(', '),
      goal: row[4],
      actors: lesson.actors,
      color: false,
      control: row[8],
    });
    criteria[lesson.id] = lesson.criteria;
    art[lesson.id] = lesson.pixar;
    const body = {
      scripts: lesson.scripts,
      vars: lesson.vars,
      lists: lesson.lists || {},
      hiddenVars: lesson.hiddenVars,
      bugs: lesson._bugs,
      count: 1,
      tests: lesson.expect,
      hint: lesson.hint,
      positions: lesson.positions,
      upright: true,
      sizes: lesson.sizes,
      layers: lesson.layers,
      round: { mode: 'click', target: 0, taps: 2, guide: lesson.guide, call: row[9], alt: 4 },
    };
    if (lesson.printBreak) body.printBreak = lesson.printBreak;
    fs.writeFileSync('data/' + lesson.id + '.js', 'makeLesson(' + JSON.stringify(lesson.id) + ', ' + JSON.stringify(body, null, 2) + ');\n');
  }
  const standText = JSON.stringify(standIns);
  const file =
    '// Vật thể tạm Đợt 2. An/M thay hình sau. Chưa nghiệm thu đồ họa.\n' +
    'const standIns = ' +
    standText +
    ';\n' +
    'for (const [code, obj] of Object.entries(standIns))\n' +
    '  obj.poses.forEach((art, i) => {\n' +
    "    pixarCache['do-hoa/pixar3d/dot-2/' + code.slice(1) + '-' + (i + 1) + '.svg'] = art;\n" +
    '  });\n' +
    'const dotTwoLessons = ' +
    JSON.stringify(catalog, null, 2) +
    ';\n' +
    'for (const lesson of dotTwoLessons) catalog.push(lesson);\n' +
    "catalog.sort((a, b) => a.id.localeCompare(b.id));\n" +
    'Object.assign(pixarArt, ' +
    JSON.stringify(art, null, 2) +
    ');\n' +
    'Object.assign(criteria, ' +
    JSON.stringify(criteria, null, 2) +
    ');\n';
  fs.writeFileSync('dot2.js', file);
  const bang = [
    '# Vật thể tạm Đợt 2',
    '',
    'Bản tạm để bài chạy đúng khung, tâm và vùng chạm. An/M thay hình sau. Đây chưa phải đồ họa đã nghiệm thu.',
    '',
    '| Mã | Tên | Khung | Tâm | Trạng thái | Bài | Tình trạng |',
    '|---|---|---|---|---|---|---|',
  ];
  for (const code of [...used].sort()) {
    const [w, h, label, , , a, b] = standInSpec[code];
    const ids = lessons.filter((l) => LOT.includes(l.id) && l.pixar[0].includes('@' + code)).map((l) => l.id);
    bang.push(
      `| ${code} | ${label} | ${w}×${h} | ${w / 2}, ${h / 2} | ${a} / ${b} | ${ids.join(', ')} | Tạm — An/M thay hình, chưa nghiệm thu |`,
    );
  }
  bang.push('');
  fs.writeFileSync('do-hoa/BANG_VAT_THE_TAM_DOT_2.md', bang.join('\n'));
  for (const lesson of lessons.filter((l) => LOT.includes(l.id)))
    console.log(lesson.id, lesson._count, 'khối, lỗi lộ', lesson._changed.join(', '));
}

emit();
