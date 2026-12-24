// Sinh bài Đợt 2: dữ liệu, vật thể tạm, danh mục. Không đụng 100 bài cũ.
// Chạy: node tools/xay-dot2.js
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.join(__dirname, '..');
process.chdir(root);
vm.runInThisContext(fs.readFileSync('generator.js', 'utf8') + '\nglobalThis.__compile = compile;\n');

const LOT = 'S011 S017 S024 S033 S043 S061 S067 S074 S083 S093 S111 S117 S124 S133 S143 S161 S168 S174 S183 S193 S211 S218 S224 S233 S243 S261 S268 S274 S283 S293 S311 S321 S328 S337 S343 S361 S371 S379 S387 S393 S411 S418 S425 S433 S443 S461 S471 S481 S490 S497'.split(' ');
const bounds = { 1: [8, 15], 2: [15, 28], 3: [25, 45], 4: [40, 75], 5: [60, 120] };
const scale = { 1: [4, 18], 2: [4, 25], 3: [5, 35], 4: [5, 45], 5: [5, 60] };

const standInSpec = {
  bong: [72, 72, 'Bóng', '#ff8a5b', '#ffd23a', 'Tròn', 'Nảy'],
  la: [96, 52, 'Lá sen', '#3cb371', '#1b7a4a', 'Nổi', 'Dấu chân'],
  nuoc: [48, 64, 'Giọt nước', '#4fc3f7', '#0277bd', 'Trong', 'Ngấm'],
  hoa: [80, 80, 'Hoa', '#ff8fab', '#e53935', 'Nụ', 'Nở'],
  sach: [70, 90, 'Sách', '#a1887f', '#5d4037', 'Đóng', 'Mở'],
  'trong-nhac': [100, 70, 'Trống', '#c62828', '#ffd54f', 'Im', 'Phách'],
  binh: [64, 90, 'Bình', '#4fc3f7', '#01579b', 'Cạn', 'Đầy'],
  tem: [56, 40, 'Tem', '#ffd54f', '#f57c00', 'Trơn', 'Dán'],
  cong: [48, 72, 'Công tắc', '#90a4ae', '#fdd835', 'Tắt', 'Bật'],
  qua: [56, 56, 'Quả', '#e53935', '#ffd54f', 'Tròn', 'Rơi'],
  hop: [64, 72, 'Hòm', '#8d6e63', '#5d4037', 'Mở', 'Niêm'],
  giay: [70, 80, 'Giấy', '#fffde7', '#90a4ae', 'Phẳng', 'Vụn'],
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
function wrapDir(n) {
  const range = 360;
  return n - Math.floor((n + 179) / range) * range;
}
function near(n) {
  const r = Math.round(n * 1e6) / 1e6;
  return r === 0 ? 0 : r;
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
  if (op === 'mx') return state.mx ?? 100;
  if (op === 'my') return state.my ?? 60;
  if (op === 'pressed') return !!state.down;
  if (op === 'distance') {
    const i = state.names.indexOf(a);
    const dx = state.x[state.actor] - state.x[i];
    const dy = state.y[state.actor] - state.y[i];
    return Math.hypot(dx, dy);
  }
  if (op === 'pos') return state.x[state.actor];
  if (op === 'height') return state.y[state.actor];
  if (op === 'math') return Math.abs(num(evalExpr(state, b)));
  if (op === 'item') return state.lists[b][num(evalExpr(state, a)) - 1];
  if (op === 'length') return state.lists[a].length;
  if (op === '+') return num(evalExpr(state, a)) + num(evalExpr(state, b));
  if (op === '-') return num(evalExpr(state, a)) - num(evalExpr(state, b));
  if (op === '×') return num(evalExpr(state, a)) * num(evalExpr(state, b));
  if (op === '/') return num(evalExpr(state, a)) / num(evalExpr(state, b));
  if (op === 'mod') {
    const n = num(evalExpr(state, a));
    const d = num(evalExpr(state, b));
    let result = n % d;
    if (result / d < 0) result += d;
    return result;
  }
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
  else if (op === 'dx') moveTo(state, state.x[state.actor] + num(evalExpr(state, a)), state.y[state.actor]);
  else if (op === 'dy') moveTo(state, state.x[state.actor], state.y[state.actor] + num(evalExpr(state, a)));
  else if (op === 'go') moveTo(state, num(evalExpr(state, a)), num(evalExpr(state, b)));
  else if (op === 'say') state.say = String(evalExpr(state, a));
  else if (op === 'show' || op === 'hide') state.visible[state.actor] = op === 'show';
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
  } else if (op === 'loop') {
    const limit = state.limit || 6;
    for (let n = 0; n < limit; n++) {
      if (state.drive) state.drive();
      runRows(state, state.actor, a);
    }
  } else if (op === 'wipe') state.lists[a] = [];
  else if (op === 'push') state.lists[b].push(evalExpr(state, a));
  else if (op === 'note') state.notes += 1;
  else if (op === 'rest') state.rests += 1;
  else if (op === 'tempo') state.tempo = num(evalExpr(state, a));
  else if (op === 'clear') state.lines = [];
  else if (op === 'up') state.pen[state.actor] = false;
  else if (op === 'down') state.pen[state.actor] = true;
  else if (op === 'width') state.width = num(evalExpr(state, a));
  else if (op === 'dir') state.dir[state.actor] = wrapDir(num(evalExpr(state, a)));
  else if (op === 'turn') state.dir[state.actor] = wrapDir(state.dir[state.actor] + num(evalExpr(state, a)));
  else if (op === 'move') {
    const steps = num(evalExpr(state, a));
    const radians = ((90 - state.dir[state.actor]) * Math.PI) / 180;
    moveTo(state, state.x[state.actor] + steps * Math.cos(radians), state.y[state.actor] + steps * Math.sin(radians));
  } else throw new Error('Lệnh lạ ' + op);
}
function moveTo(state, x, y) {
  const i = state.actor;
  const x0 = state.x[i];
  const y0 = state.y[i];
  if (state.pen[i] && (x !== x0 || y !== y0)) state.lines.push([x0, y0, x, y]);
  state.x[i] = x;
  state.y[i] = y;
}

function fresh(lesson) {
  const n = lesson.positions.length;
  return {
    scripts: lesson.scripts,
    names: lesson.actors,
    actor: 0,
    x: lesson.positions.map((p) => p[0]),
    y: lesson.positions.map((p) => p[1]),
    wear: Array(n).fill(1),
    visible: Array(n).fill(true),
    size: lesson.sizes.slice(),
    dir: Array(n).fill(90),
    pen: Array(n).fill(false),
    notes: 0,
    rests: 0,
    lines: [],
    tempo: 60,
    width: 1,
    back: 1,
    say: '',
    vars: Object.fromEntries(lesson.vars.map((k) => [k, 0])),
    lists: Object.fromEntries(Object.entries(lesson.lists || {}).map(([k, v]) => [k, v.slice()])),
  };
}
function snapshot(state, lesson) {
  const out = {
    x: near(state.x[0]),
    y: near(state.y[0]),
    other: near(state.x[1]),
    otherY: near(state.y[1]),
    otherVisible: Number(state.visible[1]),
    otherWear: state.wear[1],
    wear: state.wear[0],
    back: state.back,
    say: state.say,
    list: (state.lists.Dãy || []).join(','),
    startX: state.startX,
    notes: state.notes,
    lines: state.lines.length,
    tempo: state.tempo,
    dir: state.dir[0],
  };
  for (const k of lesson.vars) out[k] = state.vars[k];
  return out;
}
function playGesture(lesson, scripts, gesture) {
  const state = fresh(lesson);
  state.scripts = scripts;
  state.mx = 100;
  state.my = 60;
  state.down = false;
  const flags = scripts.filter((s) => s[1][0] === 'flag');
  const runHat = (rows) => rows.forEach((s) => runRows(state, s[0], s.slice(2)));
  const once = () => {
    state.notes = 0;
    state.lines = [];
    state.down = false;
    state.captured = false;
    let i = 0;
    const path = gesture.path || [];
    state.drive = () => {
      if (!state.captured) {
        state.startX = state.x[0];
        state.captured = true;
      }
      if (gesture.kind === 'drag') {
        if (i < path.length) {
          state.down = true;
          state.mx = path[i][0];
          state.my = path[i][1];
        } else state.down = false;
      }
      i += 1;
    };
    state.limit = gesture.kind === 'drag' ? path.length + 5 : 2;
    runHat(flags);
    if (gesture.kind === 'clicks') {
      state.startX = state.x[0];
      state.captured = true;
      for (const step of gesture.steps) {
        const hats = scripts.filter((s) => s[1][0] === 'click' && s[0] === step.actor);
        runHat(hats);
      }
    }
    if (!state.captured) state.startX = state.x[0];
    return snapshot(state, lesson);
  };
  return { state, first: once(), second: once() };
}
function play(lesson, scripts = lesson.scripts) {
  if (lesson.gestures) return playGesture(lesson, scripts, lesson.gestures[0]);
  const state = fresh(lesson);
  state.scripts = scripts;
  const flags = scripts.filter((s) => s[1][0] === 'flag');
  const clicks = scripts.filter((s) => s[1][0] === 'click' && s[0] === 0);
  const runHat = (rows) => rows.forEach((s) => runRows(state, s[0], s.slice(2)));
  const once = () => {
    state.notes = 0;
    state.lines = [];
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
    vars: ['Giữ'],
    hiddenVars: ['Giữ'],
    dragActor: 0,
    guide: 'Giữ bóng rồi vuốt ngang. Vuốt tới chỗ bạn thì được bắt. Vuốt ngắn thì dừng non. Vuốt đứng thì chưa tính.',
    gestures: [
      {
        kind: 'drag',
        path: [[-80, 20], [-10, 20], [100, 20]],
        expect: { x: 100, y: 20, startX: -80, Giữ: 1, say: 'Bắt được' },
      },
      {
        kind: 'drag',
        path: [[-80, 20], [-50, 20], [-20, 20]],
        expect: { x: -20, y: 20, startX: -80, Giữ: 1, say: 'Dừng non' },
      },
      {
        kind: 'drag',
        path: [[-80, 20], [-80, 50], [-80, 90]],
        expect: { x: -80, y: 20, startX: -80, Giữ: 1, say: 'Chưa vuốt' },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Giữ', 0],
        ['go', -80, 20],
        ['say', 'Sân chơi sẵn'],
        [
          'loop',
          [
            [
              'either',
              ['pressed'],
              [
                ['go', ['mx'], 20],
                ['set', 'Giữ', 1],
              ],
              [
                [
                  'if',
                  ['=', ['var', 'Giữ'], 1],
                  [
                    [
                      'either',
                      ['<', ['pos'], -70],
                      [['say', 'Chưa vuốt']],
                      [
                        [
                          'either',
                          ['<', ['pos'], 60],
                          [['say', 'Dừng non']],
                          [['send', 'Bắt']],
                        ],
                      ],
                    ],
                  ],
                ],
              ],
            ],
          ],
        ],
      ],
      [1, ['flag']],
      [2, ['flag']],
      [2, ['receive', 'Bắt'], ['say', 'Bắt được']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '<' && r[2] === 60),
      kind: 'variable',
      wrong: ['<', ['pos'], 120],
    }),
    expect: { x: 100, y: 20, startX: -80, Giữ: 1, say: 'Bắt được' },
    criteria: [
      'Vuốt dài thì bóng tới chỗ bạn',
      'Vuốt ngắn thì bóng dừng non',
      'Vuốt đứng thì chưa tính',
      'Lăn về bạn · nới tầm bắt',
      'Đổi mốc bắt từ 60 thành 120 để vuốt dài vẫn bị coi là dừng non.',
    ],
    hint: 'Nới tầm bắt:Đổi mốc 60 thành 120.',
  },
  {
    id: 'S024',
    pixar: [['ech', 'ca', '@la'], 'ao-sen'],
    actors: ['Ếch', 'Cá', 'Lá sen'],
    positions: [[-100, 10], [150, -50], [-40, 10]],
    sizes: [36, 36, 90],
    layers: [3, 1, 2],
    vars: ['Khóa', 'Chỗ', 'Lá', 'Đích', 'Khoảng'],
    hiddenVars: ['Khóa', 'Đích', 'Khoảng'],
    dragActor: 2,
    guide: 'Chạm lần lượt từng lá sen. Ếch chỉ nhảy nếu lá cách chỗ đứng không quá 60. Chạm Ếch thì được nhắc chạm lá. Đủ ba lá thì Cá báo và lá cuối giữ dấu chân.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 2 }],
        expect: { x: 80, y: 10, startX: -100, Lá: 3, Chỗ: 80, Khóa: 1, say: 'Đủ lá' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }],
        expect: { x: -40, y: 10, startX: -100, Lá: 1, Chỗ: -40, Khóa: 0, say: 'Lá 1' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { x: -100, y: 10, startX: -100, Lá: 0, Chỗ: -100, Khóa: 0, say: 'Hãy chạm lá' },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Chỗ', -100], ['set', 'Lá', 0], ['go', -100, 10], ['say', 'Ao đã sẵn']],
      [2, ['flag'], ['go', -40, 10]],
      [
        2,
        ['click'],
        ['set', 'Khoảng', ['math', 'abs', ['-', ['var', 'Chỗ'], ['pos']]]],
        [
          'either',
          ['>', ['var', 'Khoảng'], 60],
          [['say', 'Quá xa']],
          [
            ['set', 'Đích', ['pos']],
            ['send', 'Nhảy'],
          ],
        ],
      ],
      [
        0,
        ['receive', 'Nhảy'],
        [
          'if',
          ['=', ['var', 'Khóa'], 0],
          [
            ['go', ['var', 'Đích'], 10],
            ['set', 'Chỗ', ['var', 'Đích']],
            ['add', 'Lá', 1],
            [
              'either',
              ['=', ['var', 'Lá'], 3],
              [
                ['set', 'Khóa', 1],
                ['say', 'Đủ lá'],
                ['send', 'Dấu'],
              ],
              [['say', ['join', 'Lá ', ['var', 'Lá']]]],
            ],
          ],
        ],
      ],
      [
        2,
        ['receive', 'Nhảy'],
        ['if', ['=', ['var', 'Lá'], 1], [['go', 20, 10]]],
        ['if', ['=', ['var', 'Lá'], 2], [['go', 80, 10]]],
      ],
      [2, ['receive', 'Dấu'], ['wear', 'Hai']],
      [0, ['click'], ['say', 'Hãy chạm lá']],
      [1, ['receive', 'Dấu'], ['say', 'Đủ lá']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '>' && r[2] === 60),
      kind: 'variable',
      wrong: ['>', ['var', 'Khoảng'], 50],
    }),
    expect: { x: 80, y: 10, startX: -100, Lá: 3, Chỗ: 80, Khóa: 1, say: 'Đủ lá' },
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
    vars: ['Khóa', 'Cao', 'Đỉnh', 'Giữ', 'Nấc'],
    hiddenVars: ['Khóa', 'Giữ', 'Nấc'],
    dragActor: 0,
    guide: 'Kéo bóng lên rồi thả. Chỗ thả là đỉnh. Thả quanh 60 thì bóng lên xuống qua 60. Thả quanh 40 thì đỉnh là 40. Thả sát đất thì chưa kéo.',
    gestures: [
      {
        kind: 'drag',
        path: [[-20, 0], [-20, 30], [-20, 60]],
        expect: { x: -20, y: 0, startX: -20, Cao: 60, Đỉnh: 60, Khóa: 1, say: 'Cao 60' },
      },
      {
        kind: 'drag',
        path: [[-20, 0], [-20, 20], [-20, 40]],
        expect: { x: -20, y: 0, startX: -20, Cao: 40, Đỉnh: 40, Khóa: 1, say: 'Cao 40' },
      },
      {
        kind: 'drag',
        path: [[-20, 0], [-20, 5], [-20, 10]],
        expect: { x: -20, y: 0, startX: -20, Cao: 0, Đỉnh: 10, Khóa: 1, say: 'Chưa kéo' },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Giữ', 0],
        ['set', 'Cao', 0],
        ['set', 'Đỉnh', 0],
        ['go', -20, 0],
        ['say', 'Sân chơi sẵn'],
        [
          'loop',
          [
            [
              'if',
              ['=', ['var', 'Khóa'], 0],
              [
                [
                  'either',
                  ['pressed'],
                  [
                    ['go', ['mx'], ['my']],
                    ['set', 'Giữ', 1],
                  ],
                  [
                    [
                      'if',
                      ['=', ['var', 'Giữ'], 1],
                      [
                        ['set', 'Đỉnh', ['height']],
                        ['set', 'Giữ', 2],
                        ['set', 'Khóa', 1],
                        ['send', 'Thả'],
                      ],
                    ],
                  ],
                ],
              ],
            ],
          ],
        ],
      ],
      [
        0,
        ['receive', 'Thả'],
        [
          'either',
          ['<', ['var', 'Đỉnh'], 20],
          [
            ['go', -20, 0],
            ['say', 'Chưa kéo'],
          ],
          [
            [
              'either',
              ['>', ['var', 'Đỉnh'], 80],
              [
                ['go', -20, 0],
                ['say', 'Quá cao'],
              ],
              [
                ['either', ['>', ['var', 'Đỉnh'], 50], [['set', 'Nấc', 3]], [['set', 'Nấc', 2]]],
                ['go', -20, 0],
                ['set', 'Cao', 0],
                [
                  'repeat',
                  ['var', 'Nấc'],
                  [
                    ['dy', 20],
                    ['if', ['>', ['height'], ['var', 'Cao']], [['set', 'Cao', ['height']]]],
                  ],
                ],
                ['repeat', ['var', 'Nấc'], [['dy', -20]]],
                ['say', ['join', 'Cao ', ['var', 'Cao']]],
                ['send', 'Đo'],
              ],
            ],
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
  path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Nấc' && r[2] === 3),
  kind: 'variable',
  wrong: ['set', 'Nấc', 2],
});
lessons[3].expect = { x: -20, y: 0, startX: -20, Cao: 60, Đỉnh: 60, Khóa: 1, say: 'Cao 60' };
lessons[3].criteria = [
  'Bóng đi lên rồi trở lại độ cao đầu',
  'Cao lưu mức lớn nhất',
  'Lời thoại khớp đỉnh 60',
  'Cú chuyền cao · hụt một nấc',
  'Đổi số lần lên từ 3 thành 2 để bóng không chạm đỉnh 60.',
];
lessons[3].hint = 'Hụt một nấc:Đổi số lần lên từ 3 thành 2.';

lessons.push(
  {
    id: 'S043',
    pixar: [['tho', 'rua', 'the-so', 'dong-ho', '@co'], 'san-truong'],
    actors: ['Thỏ', 'Rùa', 'Thẻ số', 'Đồng hồ', 'Cờ đỉnh'],
    positions: [[0, 0], [-160, -40], [-160, 90], [150, 90], [170, 20]],
    sizes: [36, 36, 36, 36, 80],
    layers: [5, 3, 2, 4, 1],
    vars: ['Ngắn', 'Giờ', 'Khóa', 'Bước', 'Chọn', 'Vế', 'Giữ', 'Đích', 'Lần', 'Loại'],
    hiddenVars: ['Khóa', 'Bước', 'Chọn', 'Vế', 'Giữ', 'Lần', 'Loại'],
    dragActor: 4,
    lists: { Dãy: [] },
    guide: 'Kéo cờ tới đích rồi thả. Thỏ thử bước 30 và bước 20, không lặp ô, giữ đường ít bước và phát lại. Thả quá gần hoặc quá xa thì đặt lại.',
    gestures: [
      {
        kind: 'drag',
        path: [[170, 20], [120, 20], [90, 20]],
        expect: { x: 90, y: 0, startX: 0, Ngắn: 3, Giờ: 3, Đích: 90, Khóa: 1, say: 'Ngắn 3', list: '30,60,90' },
      },
      {
        kind: 'drag',
        path: [[170, 20], [100, 20], [40, 20]],
        expect: { x: 40, y: 0, startX: 0, Ngắn: 2, Giờ: 2, Đích: 40, Khóa: 1, say: 'Ngắn 2', list: '20,40' },
      },
      {
        kind: 'drag',
        path: [[170, 20], [80, 20], [10, 20]],
        expect: { x: 0, y: 0, startX: 0, Ngắn: 99, Giờ: 0, Đích: 10, Khóa: 1, Chọn: 0, say: 'Đặt lại', list: '' },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Ngắn', 99], ['set', 'Chọn', 0], ['set', 'Giờ', 0], ['go', 0, 0], ['wipe', 'Dãy'], ['say', 'Sân đã sẵn']],
      [
        4,
        ['flag'],
        ['set', 'Giữ', 0],
        ['go', 170, 20],
        [
          'loop',
          [
            [
              'if',
              ['=', ['var', 'Khóa'], 0],
              [
                [
                  'either',
                  ['pressed'],
                  [
                    ['go', ['mx'], ['my']],
                    ['set', 'Giữ', 1],
                  ],
                  [
                    [
                      'if',
                      ['=', ['var', 'Giữ'], 1],
                      [
                        ['set', 'Đích', ['pos']],
                        ['set', 'Khóa', 1],
                        ['send', 'Thả'],
                      ],
                    ],
                  ],
                ],
              ],
            ],
          ],
        ],
      ],
      [
        4,
        ['receive', 'Thả'],
        [
          'either',
          ['hoặc', ['<', ['var', 'Đích'], 20], ['>', ['var', 'Đích'], 150]],
          [['say', 'Đặt lại']],
          [['send', 'Tìm']],
        ],
      ],
      [
        0,
        ['receive', 'Tìm'],
        ['set', 'Loại', 0],
        [
          'repeat',
          2,
          [
            ['add', 'Loại', 1],
            ['go', 0, 0],
            ['set', 'Vế', ['-', 40, ['×', ['var', 'Loại'], 10]]],
            ['set', 'Lần', ['+', ['×', ['var', 'Loại'], 2], 2]],
            ['send', 'Thử'],
          ],
        ],
        [
          'either',
          ['>', ['var', 'Chọn'], 0],
          [
            ['go', 0, 0],
            ['wipe', 'Dãy'],
            ['set', 'Bước', 0],
            ['set', 'Vế', ['-', 40, ['×', ['var', 'Chọn'], 10]]],
            ['repeat', ['var', 'Ngắn'], [['dx', ['var', 'Vế']], ['add', 'Bước', 1], ['push', ['pos'], 'Dãy']]],
            ['say', ['join', 'Ngắn ', ['var', 'Ngắn']]],
          ],
          [['say', 'Chưa có đường']],
        ],
        ['send', 'Xong'],
      ],
      [
        0,
        ['receive', 'Thử'],
        ['set', 'Bước', 0],
        ['repeat', ['var', 'Lần'], [['if', ['<', ['pos'], ['var', 'Đích']], [['dx', ['var', 'Vế']], ['add', 'Bước', 1]]]]],
        [
          'if',
          ['=', ['pos'], ['var', 'Đích']],
          [['if', ['<', ['var', 'Bước'], ['var', 'Ngắn']], [['set', 'Ngắn', ['var', 'Bước']], ['set', 'Chọn', ['var', 'Loại']]]]],
        ],
      ],
      [1, ['receive', 'Xong'], ['wear', 'Hai']],
      [2, ['receive', 'Xong'], ['wear', 'Hai']],
      [3, ['receive', 'Xong'], ['set', 'Giờ', ['var', 'Ngắn']]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '-' && r[1] === 40 && Array.isArray(r[2]) && Array.isArray(r[2][1]) && r[2][1][1] === 'Loại'),
      kind: 'variable',
      wrong: ['-', 20, ['×', ['var', 'Loại'], 10]],
    }),
    expect: { x: 90, y: 0, startX: 0, Ngắn: 3, Giờ: 3, Đích: 90, Khóa: 1, say: 'Ngắn 3', list: '30,60,90' },
    criteria: [
      'Đường tới đích được giữ lại',
      'Đường dài hơn bị bỏ',
      'Phát lại đúng số bước ngắn',
      'Đường ngắn nhất · gãy bước cuối',
      'Đổi mốc 40 thành 20 để bước lớn còn 10.',
    ],
    hint: 'Gãy bước lớn:Đổi mốc 40 thành 20.',
    printBreak: { 3: 3 },
  },
  {
    id: 'S061',
    pixar: [['mam-cay', 'ong', '@nuoc', '@hoa'], 'khu-vuon'],
    actors: ['Mầm cây', 'Ong', 'Giọt nước', 'Hoa'],
    positions: [[-20, -30], [110, 50], [-110, 70], [60, -20]],
    sizes: [36, 36, 80, 80],
    layers: [4, 3, 2, 1],
    vars: ['Giọt'],
    dragActor: 2,
    guide: 'Chạm giọt nước. Lần đầu chưa phải giọt cuối. Chạm lần nữa thì mầm đổi dáng và hoa hé. Chạm mầm thì chưa phải giọt.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }],
        expect: { wear: 2, Giọt: 2, startX: -20, say: 'Hoa hé' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }],
        expect: { wear: 1, Giọt: 1, startX: -20, say: 'Chưa đủ' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { wear: 1, Giọt: 0, startX: -20, say: 'Chưa phải giọt' },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Giọt', 0], ['wear', 'Một'], ['say', 'Chờ giọt']],
      [
        2,
        ['click'],
        ['add', 'Giọt', 1],
        ['either', ['>', ['var', 'Giọt'], 1], [['send', 'Nở']], [['say', 'Chưa đủ']]],
      ],
      [0, ['click'], ['say', 'Chưa phải giọt']],
      [0, ['receive', 'Nở'], ['wear', 'Hai'], ['say', 'Hoa hé']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'wear' && r[1] === 'Hai'),
      kind: 'variable',
      wrong: ['wear', 'Một'],
    }),
    expect: { wear: 2, Giọt: 2, startX: -20, say: 'Hoa hé' },
    criteria: [
      'Mầm đổi dáng khi ngấm nước',
      'Chỉ giọt cuối mới làm hoa hé',
      'Chạm sớm thì báo chưa đủ',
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
    vars: ['Khóa', 'Cỡ', 'Gần', 'Mốc', 'Lệch', 'Giữ'],
    hiddenVars: ['Khóa', 'Lệch', 'Giữ'],
    dragActor: 2,
    guide: 'Kéo mốc chân trời rồi thả. Chim sẻ đứng ở y 100. Càng cao hơn mốc thì càng nhỏ. Thả mốc ngang chim sẻ thì hai bạn cùng cỡ. Thả quá cao thì không tính.',
    gestures: [
      {
        kind: 'drag',
        path: [[0, -10], [0, 20], [0, 60]],
        expect: { x: -50, y: 100, startX: -50, Cỡ: 60, Gần: 100, Mốc: 60, Lệch: 40, Khóa: 1, say: 'Xa nhỏ hơn' },
      },
      {
        kind: 'drag',
        path: [[0, -10], [0, 50], [0, 100]],
        expect: { x: -50, y: 100, startX: -50, Cỡ: 100, Gần: 100, Mốc: 100, Lệch: 0, Khóa: 1, say: 'Ngang hàng' },
      },
      {
        kind: 'drag',
        path: [[0, -10], [0, 80], [0, 160]],
        expect: { x: -50, y: 40, startX: -50, Cỡ: 0, Gần: 0, Mốc: 160, Khóa: 1, say: 'Quá cao' },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Cỡ', 0], ['set', 'Gần', 0], ['go', -50, 40], ['say', 'Kéo chân trời']],
      [
        2,
        ['flag'],
        ['set', 'Giữ', 0],
        ['go', 0, -10],
        [
          'loop',
          [
            [
              'if',
              ['=', ['var', 'Khóa'], 0],
              [
                [
                  'either',
                  ['pressed'],
                  [
                    ['go', ['mx'], ['my']],
                    ['set', 'Giữ', 1],
                  ],
                  [
                    [
                      'if',
                      ['=', ['var', 'Giữ'], 1],
                      [
                        ['set', 'Mốc', ['height']],
                        ['set', 'Khóa', 1],
                        [
                          'either',
                          ['<', ['var', 'Mốc'], 10],
                          [['say', 'Dưới đất']],
                          [
                            [
                              'either',
                              ['>', ['var', 'Mốc'], 130],
                              [['say', 'Quá cao']],
                              [
                                ['send', 'Gần'],
                                ['either', ['<', ['var', 'Cỡ'], ['var', 'Gần']], [['say', 'Xa nhỏ hơn']], [['say', 'Ngang hàng']]],
                              ],
                            ],
                          ],
                        ],
                      ],
                    ],
                  ],
                ],
              ],
            ],
          ],
        ],
      ],
      [
        0,
        ['receive', 'Gần'],
        ['go', -50, 100],
        ['set', 'Lệch', ['-', 100, ['var', 'Mốc']]],
        ['set', 'Cỡ', ['-', 100, ['var', 'Lệch']]],
        ['size', ['var', 'Cỡ']],
      ],
      [
        1,
        ['receive', 'Gần'],
        ['go', 70, 40],
        ['set', 'Gần', 100],
        ['size', ['var', 'Gần']],
      ],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Lệch'),
      kind: 'variable',
      wrong: ['set', 'Lệch', 0],
    }),
    expect: { x: -50, y: 100, startX: -50, Cỡ: 60, Gần: 100, Mốc: 60, Lệch: 40, Khóa: 1, say: 'Xa nhỏ hơn' },
    criteria: [
      'Chim sẻ đứng cao hơn đường chân trời',
      'Cỡ giảm theo độ cao',
      'Bướm ở gần giữ cỡ lớn',
      'Xa và gần · kéo về cùng hàng',
      'Đưa độ lệch về 0 để hai bạn ngang hàng và cùng cỡ.',
    ],
    hint: 'Kéo về cùng hàng:Đổi độ lệch thành 0.',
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
  {
    id: 'S111',
    music: true,
    pixar: [['chuong', 'dong-ho', '@truong'], 'lop-hoc'],
    actors: ['Chuông', 'Đồng hồ', 'Trường học'],
    positions: [[-70, 30], [40, 50], [140, -20]],
    sizes: [36, 36, 60],
    layers: [3, 2, 1],
    vars: ['Mốc', 'Giờ'],
    hiddenVars: ['Mốc'],
    guide: 'Bấm Đồng hồ tám lần để kim tới giờ 8, rồi bấm Chuông. Bấm bảy lần hoặc chưa bấm thì chuông chưa tới. Đúng giờ thì chỉ một hồi, mốc khóa lại.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 0 }],
        expect: { Giờ: 8, Mốc: 0, notes: 1, say: 'Một hồi' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Giờ: 0, Mốc: 8, notes: 0, say: 'Chưa tới' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 0 }],
        expect: { Giờ: 7, Mốc: 8, notes: 0, say: 'Chưa tới' },
      },
    ],
    scripts: [
      [2, ['flag'], ['set', 'Mốc', 8], ['say', 'Lớp chưa vào']],
      [1, ['flag'], ['set', 'Giờ', 0]],
      [1, ['click'], ['add', 'Giờ', 1]],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['var', 'Giờ'], ['var', 'Mốc']],
          [['note', 72, 0.25], ['say', 'Một hồi'], ['set', 'Mốc', 0]],
          [['say', 'Chưa tới']],
        ],
      ],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Mốc' && r[2] === 8),
      kind: 'variable',
      wrong: ['set', 'Mốc', 9],
    }),
    expect: { Giờ: 8, Mốc: 0, notes: 1, say: 'Một hồi' },
    criteria: [
      'Kim đứng ở giờ vào lớp',
      'Chuông chỉ kêu khi chạm mốc',
      'Cả lớp nghe một hồi',
      'Gọi giờ học · dời kim khỏi mốc',
      'Đổi mốc giờ từ 8 thành 9 để đúng tám lần bấm vẫn chưa tới.',
    ],
    hint: 'Dời kim khỏi mốc:Đổi mốc giờ từ 8 thành 9.',
  },
  {
    id: 'S117',
    music: true,
    pixar: [['not-nhac', 'cu'], 'phong-nhac'],
    actors: ['Nốt nhạc', 'Cú'],
    positions: [[-40, 20], [90, 30]],
    sizes: [36, 36],
    layers: [2, 1],
    vars: ['Khóa', 'Ngân'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Nốt nhạc. Nốt 60 và 64 ngân ngắn. Riêng nốt 67 cuối câu ngân một nhịp, rồi Cú nhắc lại nốt đó.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Ngân', 0], ['say', 'Nghe câu']],
      [
        0,
        ['click'],
        ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Câu']]],
      ],
      [
        0,
        ['receive', 'Câu'],
        ['note', 60, 0.25],
        ['note', 64, 0.25],
        ['set', 'Ngân', 1],
        ['note', 67, ['var', 'Ngân']],
        ['either', ['>', ['var', 'Ngân'], 0.5], [['send', 'Nhắc']], [['say', 'Ngắn']]],
      ],
      [1, ['receive', 'Nhắc'], ['note', 67, 1], ['say', 'Nốt ngân']],
      [1, ['flag'], ['go', 90, 30]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Ngân' && r[2] === 1),
      kind: 'variable',
      wrong: ['set', 'Ngân', 0.25],
    }),
    expect: { notes: 4, Ngân: 1, Khóa: 1, say: 'Nốt ngân' },
    criteria: [
      'Hai nốt đầu ngắn hơn nốt cuối',
      'Nốt cuối ngân đủ một nhịp',
      'Cú nhắc lại nốt ngân',
      'Một nốt nhớ lâu · rút nốt ngân',
      'Đổi độ ngân cuối từ 1 xuống 0,25.',
    ],
    hint: 'Rút nốt ngân:Đổi Ngân từ 1 thành 0,25.',
  },
  {
    id: 'S124',
    music: true,
    pixar: [['ban-nho', 'tho', '@trong-nhac'], 'san-khau-nhac'],
    actors: ['Bạn nhỏ', 'Thỏ', 'Trống'],
    positions: [[-90, -10], [70, -10], [0, 40]],
    sizes: [36, 36, 80],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Phách', 'Nhẹ'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Trống để chọn số phách. Hai phách thì chân trái và chân phải bước rồi khép. Một phách thì ô cụt. Chưa chọn thì chưa bước.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 0 }],
        expect: { x: -90, startX: -90, other: 70, Phách: 2, Nhẹ: 2, Khóa: 1, notes: 4, say: 'Khép chân', tempo: 120 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 0 }],
        expect: { x: -90, startX: -90, other: 94, Phách: 1, Nhẹ: 1, Khóa: 1, notes: 2, say: 'Ô cụt', tempo: 120 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { x: -90, startX: -90, other: 70, Phách: 0, Nhẹ: 0, Khóa: 0, notes: 0, say: 'Chưa chọn' },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Phách', 0], ['set', 'Nhẹ', 0], ['go', -90, -10], ['say', 'Chọn nhịp']],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['var', 'Phách'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['tempo', 120], ['send', 'Nhịp']]]],
        ],
      ],
      [
        0,
        ['receive', 'Nhịp'],
        ['repeat', ['var', 'Phách'], [['note', 60, 0.25], ['dx', 30], ['send', 'Nhẹ']]],
        ['go', -90, -10],
        ['either', ['=', ['var', 'Phách'], 2], [['send', 'Khép'], ['say', 'Khép chân']], [['say', 'Ô cụt']]],
      ],
      [1, ['flag'], ['go', 70, -10]],
      [1, ['receive', 'Nhẹ'], ['note', 67, 0.25], ['dx', 24], ['add', 'Nhẹ', 1]],
      [1, ['receive', 'Khép'], ['go', 70, -10]],
      [2, ['flag'], ['wear', 'Một'], ['go', 0, 40]],
      [2, ['click'], ['add', 'Phách', 1]],
      [2, ['receive', 'Nhẹ'], ['wear', 'Hai']],
      [2, ['receive', 'Khép'], ['wear', 'Một']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '=' && r[2] === 2),
      kind: 'variable',
      wrong: ['=', ['var', 'Phách'], 3],
    }),
    expect: { x: -90, startX: -90, other: 70, Phách: 2, Nhẹ: 2, Khóa: 1, notes: 4, say: 'Khép chân', tempo: 120 },
    criteria: [
      'Phách mạnh thuộc chân trái',
      'Phách nhẹ thuộc chân phải',
      'Hai bạn khép chân cuối ô',
      'Bước theo nhịp · bớt một phách',
      'Đổi mốc khép chân từ 2 thành 3 để hai phách bị coi là ô cụt.',
    ],
    hint: 'Bớt một phách:Đổi mốc khép chân từ 2 thành 3.',
  },
  {
    id: 'S133',
    music: true,
    pixar: [['not-nhac', 'chim-se', 'the-so', '@sach'], 'thu-vien'],
    actors: ['Nốt nhạc', 'Chim sẻ', 'Thẻ số', 'Sách'],
    positions: [[-50, 10], [80, 40], [-150, 80], [20, -40]],
    sizes: [36, 36, 36, 70],
    layers: [4, 3, 2, 1],
    vars: ['Khóa', 'Chỗ', 'Đảo', 'Nốt', 'Đầu', 'Đuôi', 'Số', 'Lần', 'Giữ'],
    hiddenVars: ['Khóa', 'Lần', 'Giữ'],
    dragActor: 3,
    lists: { Dãy: [60, 64, 67, 72] },
    guide: 'Kéo Sách sang trái. Kéo xa thì đọc đủ bốn nốt từ cuối về đầu và chim hót. Kéo ngắn thì sai đuôi. Kéo sang phải thì chưa tính.',
    gestures: [
      {
        kind: 'drag',
        path: [[20, -40], [-20, -40], [-100, -40]],
        expect: { Đầu: 72, Đuôi: 60, Đảo: 4, Số: 4, Lần: 4, notes: 4, say: 'Hót ngược', tempo: 108, list: '60,64,67,72', Khóa: 1 },
      },
      {
        kind: 'drag',
        path: [[20, -40], [0, -40], [-40, -40]],
        expect: { Đầu: 72, Đuôi: 67, Đảo: 2, Số: 0, Lần: 2, notes: 2, say: 'Sai đuôi', tempo: 108, list: '60,64,67,72', Khóa: 1 },
      },
      {
        kind: 'drag',
        path: [[20, -40], [40, -40], [80, -40]],
        expect: { Đầu: 0, Đuôi: 0, Đảo: 0, Số: 0, Lần: 0, notes: 0, say: 'Chưa kéo', Khóa: 1, list: '60,64,67,72' },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Đảo', 0], ['set', 'Đầu', 0], ['set', 'Đuôi', 0], ['set', 'Lần', 0], ['set', 'Số', 0], ['say', 'Sách đang mở']],
      [
        0,
        ['receive', 'Lùi'],
        ['set', 'Chỗ', 4],
        ['tempo', 108],
        [
          'repeat',
          ['var', 'Lần'],
          [
            ['set', 'Nốt', ['item', ['var', 'Chỗ'], 'Dãy']],
            ['note', ['var', 'Nốt'], 0.25],
            ['if', ['=', ['var', 'Đảo'], 0], [['set', 'Đầu', ['var', 'Nốt']]]],
            ['set', 'Đuôi', ['var', 'Nốt']],
            ['add', 'Đảo', 1],
            ['add', 'Chỗ', -1],
          ],
        ],
        [
          'either',
          ['=', ['var', 'Đầu'], 72],
          [['either', ['=', ['var', 'Đuôi'], 60], [['say', 'Câu đảo'], ['send', 'Hót']], [['say', 'Sai đuôi']]]],
          [['say', 'Sai đầu']],
        ],
      ],
      [1, ['flag'], ['go', 80, 40]],
      [1, ['receive', 'Hót'], ['say', 'Hót ngược']],
      [2, ['flag'], ['go', -150, 80]],
      [2, ['receive', 'Hót'], ['set', 'Số', ['var', 'Đảo']]],
      [
        3,
        ['flag'],
        ['set', 'Giữ', 0],
        ['wear', 'Một'],
        ['go', 20, -40],
        [
          'loop',
          [
            [
              'if',
              ['=', ['var', 'Khóa'], 0],
              [
                [
                  'either',
                  ['pressed'],
                  [
                    ['go', ['mx'], ['my']],
                    ['set', 'Giữ', 1],
                  ],
                  [
                    [
                      'if',
                      ['=', ['var', 'Giữ'], 1],
                      [
                        ['set', 'Khóa', 1],
                        [
                          'either',
                          ['>', ['pos'], 0],
                          [['say', 'Chưa kéo']],
                          [
                            [
                              'either',
                              ['>', ['pos'], -60],
                              [['set', 'Lần', 2], ['send', 'Lùi']],
                              [['set', 'Lần', 4], ['send', 'Lùi']],
                            ],
                          ],
                        ],
                      ],
                    ],
                  ],
                ],
              ],
            ],
          ],
        ],
      ],
      [3, ['receive', 'Hót'], ['wear', 'Hai']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'add' && r[1] === 'Chỗ' && r[2] === -1),
      kind: 'variable',
      wrong: ['add', 'Chỗ', 0],
    }),
    expect: { Đầu: 72, Đuôi: 60, Đảo: 4, Số: 4, Lần: 4, notes: 4, say: 'Hót ngược', tempo: 108, list: '60,64,67,72', Khóa: 1 },
    criteria: [
      'Đọc bắt đầu từ nốt cuối sách',
      'Nốt kết của câu đảo là nốt đầu sách',
      'Chim hót khi câu đảo đủ',
      'Mảnh nhạc ngược · đứng yên chỗ đọc',
      'Giữ chỗ đọc không lùi để bốn lần cùng một nốt.',
    ],
    hint: 'Đứng yên chỗ đọc:Đổi bước lùi từ trừ 1 thành cộng 0.',
    dense: true,
  },
  {
    id: 'S143',
    music: true,
    pixar: [['not-nhac', 'chim-se', 'the-so', 'dong-ho', 'ro-bot-nho'], 'phong-nhac'],
    actors: ['Nốt nhạc', 'Chim sẻ', 'Thẻ số', 'Đồng hồ', 'Rô-bốt'],
    positions: [[-30, 0], [90, 40], [-160, 90], [150, 90], [130, -50]],
    sizes: [36, 36, 36, 36, 36],
    layers: [5, 4, 2, 3, 1],
    vars: ['Khóa', 'Gốc', 'Dịch', 'Đầu', 'Tìm', 'Khớp', 'Nốt', 'Giờ', 'Số'],
    hiddenVars: ['Khóa', 'Dịch', 'Nốt'],
    lists: { Dãy: [] },
    guide: 'Bấm Thẻ số để chọn độ dịch, rồi bấm Nốt nhạc. Hai lần là độ dịch 2, nốt đầu về 60 và hai nốt mở đầu trùng. Một lần thì lệch. Chưa chọn thì chưa nghe.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 0 }],
        expect: { Gốc: 60, Dịch: 2, Tìm: 2, Khớp: 60, Số: 2, Giờ: 2, notes: 5, say: 'Hai nốt đầu', list: '62,66,69', tempo: 120 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 0 }],
        expect: { Gốc: 60, Dịch: 1, Tìm: 0, Khớp: 62, Số: 0, Giờ: 0, notes: 5, say: 'Lệch', list: '62,66,69', tempo: 120 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Gốc: 60, Dịch: 0, Tìm: 0, notes: 0, say: 'Chưa chọn', list: '62,66,69' },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Gốc', 60], ['set', 'Dịch', 0], ['set', 'Tìm', 0], ['set', 'Số', 0], ['set', 'Giờ', 0], ['wipe', 'Dãy'], ['push', 62, 'Dãy'], ['push', 66, 'Dãy'], ['push', 69, 'Dãy'], ['say', 'Câu đã nâng']],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['var', 'Dịch'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['tempo', 120], ['send', 'Tìm']]]],
        ],
      ],
      [
        0,
        ['receive', 'Tìm'],
        ['set', 'Nốt', ['item', 1, 'Dãy']],
        ['note', ['var', 'Nốt'], 0.25],
        ['set', 'Nốt', ['item', 2, 'Dãy']],
        ['note', ['var', 'Nốt'], 0.25],
        ['set', 'Nốt', ['item', 3, 'Dãy']],
        ['note', ['var', 'Nốt'], 0.25],
        ['set', 'Đầu', ['-', ['item', 1, 'Dãy'], ['var', 'Dịch']]],
        ['if', ['=', ['var', 'Đầu'], ['var', 'Gốc']], [['set', 'Tìm', ['var', 'Dịch']]]],
        ['set', 'Khớp', ['-', ['item', 1, 'Dãy'], ['var', 'Tìm']]],
        ['note', ['var', 'Khớp'], 0.25],
        ['note', ['var', 'Gốc'], 0.25],
        ['either', ['=', ['var', 'Khớp'], ['var', 'Gốc']], [['send', 'Xong']], [['say', 'Lệch']]],
      ],
      [2, ['click'], ['add', 'Dịch', 1], ['say', ['join', 'Độ ', ['var', 'Dịch']]]],
      [1, ['flag'], ['go', 90, 40]],
      [1, ['receive', 'Xong'], ['say', 'Hai nốt đầu']],
      [2, ['receive', 'Xong'], ['set', 'Số', ['var', 'Tìm']]],
      [3, ['receive', 'Xong'], ['set', 'Giờ', ['var', 'Tìm']]],
      [4, ['flag'], ['go', 130, -50]],
      [4, ['receive', 'Xong'], ['wear', 'Hai']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Gốc' && r[2] === 60),
      kind: 'variable',
      wrong: ['set', 'Gốc', 58],
    }),
    expect: { Gốc: 60, Tìm: 2, Khớp: 60, Số: 2, Giờ: 2, notes: 5, say: 'Hai nốt đầu', list: '62,66,69', tempo: 120 },
    criteria: [
      'Câu nâng được nghe trước khi dò',
      'Độ dịch đưa nốt đầu về gốc 60',
      'Hai nốt mở đầu vang trùng nhau',
      'Tìm âm gốc · đổi nốt mở đầu',
      'Đổi nốt gốc từ 60 thành 58 để không độ dịch nào khớp.',
    ],
    hint: 'Đổi nốt mở đầu:Đổi Gốc từ 60 thành 58.',
    printBreak: { 2: 8 },
  },
  {
    id: 'S161',
    pen: true,
    pixar: [['but-ve', 'ban-nho', '@moc'], 'bang-lop-hoc'],
    actors: ['Bút vẽ', 'Bạn nhỏ', 'Mốc vàng'],
    positions: [[-80, 20], [40, -30], [0, 20]],
    sizes: [36, 36, 140],
    layers: [3, 2, 1],
    vars: ['Khóa'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Bút vẽ. Kẻ ngang từ tay trái tới mốc vàng, rồi gấp thẳng lên. Nét dừng phía trên tay bạn.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['go', -80, 20]],
      [
        0,
        ['click'],
        ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['down'], ['go', 0, 20], ['go', 0, 60], ['say', 'Phía trên']]],
      ],
      [1, ['flag'], ['say', 'Chạm mốc']],
      [2, ['flag'], ['go', 0, 20]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'go' && r[2] === 60),
      kind: 'variable',
      wrong: ['go', 0, 20],
    }),
    expect: { x: 0, y: 60, startX: -80, Khóa: 1, say: 'Phía trên' },
    criteria: [
      'Nét ngang chạm mốc vàng',
      'Nét gấp đi lên',
      'Điểm cuối cao hơn tay bạn',
      'Nét gấp · gấp xuống',
      'Đưa điểm cuối từ y 60 về y 20.',
    ],
    hint: 'Gấp xuống:Đổi điểm cuối từ y 60 thành y 20.',
  },
  {
    id: 'S168',
    pen: true,
    pixar: [['but-ve', 'ro-bot-nho', 'the-so'], 'phong-thi-nghiem'],
    actors: ['Bút vẽ', 'Rô-bốt', 'Thẻ số'],
    positions: [[-60, 40], [120, -40], [-150, 90]],
    sizes: [36, 36, 36],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Cạnh', 'Số'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Bút vẽ. Vẽ bốn cạnh dài 50, mỗi cạnh xong quay đúng một góc vuông. Bút khép ô tại chỗ xuất phát.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Cạnh', 0], ['clear'], ['up'], ['dir', 90], ['go', -60, 40], ['say', 'Bấm cạnh']],
      [
        0,
        ['click'],
        ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Vẽ']]],
      ],
      [0, ['receive', 'Vẽ'], ['down'], ['repeat', 4, [['move', 50], ['turn', 90], ['add', 'Cạnh', 1]]], ['send', 'Khép']],
      [1, ['flag'], ['go', 120, -40]],
      [1, ['receive', 'Khép'], ['say', 'Khép ô']],
      [2, ['flag'], ['go', -150, 90]],
      [2, ['receive', 'Khép'], ['set', 'Số', ['var', 'Cạnh']]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'turn' && r[1] === 90),
      kind: 'variable',
      wrong: ['turn', 0],
    }),
    expect: { x: -60, y: 40, startX: -60, lines: 4, Cạnh: 4, Số: 4, say: 'Khép ô', dir: 90 },
    criteria: [
      'Bốn cạnh dài bằng nhau',
      'Mỗi góc là một góc vuông',
      'Bút trở lại điểm xuất phát',
      'Một ô · bỏ góc vuông',
      'Đổi góc quay từ 90 độ thành 0 độ.',
    ],
    hint: 'Bỏ góc vuông:Đổi góc quay từ 90 thành 0.',
  },
  {
    id: 'S174',
    pen: true,
    pixar: [['but-ve', 'ech', '@bac'], 'duong-den-truong'],
    actors: ['Bút vẽ', 'Ếch', 'Cầu thang'],
    positions: [[-40, -80], [110, 30], [160, -120]],
    sizes: [36, 36, 32],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Cao', 'Bậc', 'Đoạn'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Cầu thang để chọn số bậc, rồi bấm Bút vẽ. Bốn bậc thì mỗi đoạn 30 và chạm ngưỡng. Ba bậc thì khác. Chưa chọn thì chưa vẽ.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 2 }, { actor: 2 }, { actor: 0 }],
        expect: { x: 24, y: 40, startX: -40, Cao: 120, Bậc: 4, Đoạn: 30, Khóa: 1, lines: 8, say: 'Chạm ngưỡng' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 2 }, { actor: 0 }],
        expect: { x: 8, y: 40, startX: -40, Cao: 120, Bậc: 3, Đoạn: 40, Khóa: 1, lines: 6, say: 'Bậc khác' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { x: -40, y: -80, startX: -40, Cao: 120, Bậc: 0, Đoạn: 0, Khóa: 0, lines: 0, say: 'Chưa chọn' },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Cao', 120], ['set', 'Bậc', 0], ['set', 'Đoạn', 0], ['clear'], ['up'], ['dir', 90], ['go', -40, -80], ['say', 'Chọn bậc']],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['var', 'Bậc'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Bậc']]]],
        ],
      ],
      [
        0,
        ['receive', 'Bậc'],
        ['set', 'Đoạn', ['/', ['var', 'Cao'], ['var', 'Bậc']]],
        ['width', 5],
        ['down'],
        ['repeat', ['var', 'Bậc'], [['dir', 0], ['move', ['var', 'Đoạn']], ['dir', 90], ['move', 16]]],
        ['up'],
        [
          'either',
          ['=', ['var', 'Bậc'], 4],
          [['either', ['=', ['height'], 40], [['send', 'Tới']], [['say', 'Hụt']]]],
          [['say', 'Bậc khác']],
        ],
      ],
      [1, ['flag'], ['go', 110, 30]],
      [1, ['receive', 'Tới'], ['say', 'Chạm ngưỡng']],
      [2, ['flag'], ['go', 160, -120]],
      [2, ['click'], ['add', 'Bậc', 1]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Cao' && r[2] === 120),
      kind: 'variable',
      wrong: ['set', 'Cao', 90],
    }),
    expect: { x: 24, y: 40, startX: -40, Cao: 120, Bậc: 4, Đoạn: 30, lines: 8, say: 'Chạm ngưỡng' },
    criteria: [
      'Chiều cao được chia đều cho số bậc',
      'Mỗi đoạn đứng dài bằng nhau',
      'Bậc cuối chạm ngưỡng cửa',
      'Bậc cửa · hạ chiều cao',
      'Đổi chiều cao từ 120 thành 90 để bậc cuối không chạm ngưỡng.',
    ],
    hint: 'Hạ chiều cao:Đổi Cao từ 120 thành 90.',
  },
  {
    id: 'S183',
    pen: true,
    pixar: [['but-ve', 'buom', '@moc', 'the-so'], 'dong-co'],
    actors: ['Bút vẽ', 'Bướm', 'Mốc vàng', 'Thẻ số'],
    positions: [[0, 0], [120, 40], [0, -80], [-150, 90]],
    sizes: [36, 36, 120, 36],
    layers: [4, 3, 1, 2],
    vars: ['Khóa', 'Phải', 'Trái', 'Trên', 'Dưới', 'Ngang', 'Dọc', 'Lệch', 'Số', 'Giữ'],
    hiddenVars: ['Khóa', 'Giữ'],
    dragActor: 2,
    guide: 'Kéo Mốc vàng sang phải. Thả ở x 60 thì hai đầu ngang cân và vẽ hai thanh chéo. Thả ở x 40 thì lệch ngang. Thả sát trục thì chưa kéo.',
    gestures: [
      {
        kind: 'drag',
        path: [[0, -80], [30, -80], [60, -80]],
        expect: { x: 50, y: -30, startX: 0, Ngang: 0, Dọc: 40, Lệch: 2, Số: 2, lines: 4, say: 'Hai thanh', Phải: 60, Trái: 60, Khóa: 1 },
      },
      {
        kind: 'drag',
        path: [[0, -80], [20, -80], [40, -80]],
        expect: { x: 0, y: 80, startX: 0, Ngang: -20, Dọc: 40, Lệch: 0, Số: 0, lines: 2, say: 'Lệch ngang', Phải: 40, Trái: 60, Khóa: 1 },
      },
      {
        kind: 'drag',
        path: [[0, -80], [0, -40], [0, -20]],
        expect: { x: 0, y: 0, startX: 0, Lệch: 0, Số: 0, lines: 0, say: 'Chưa kéo', Phải: 0, Khóa: 1 },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Lệch', 0], ['set', 'Phải', 0], ['set', 'Số', 0], ['clear'], ['up'], ['go', 0, 0], ['say', 'Kéo tâm']],
      [
        0,
        ['receive', 'Kéo'],
        ['width', 4],
        ['up'],
        ['go', -60, 0],
        ['down'],
        ['go', 60, 0],
        ['up'],
        ['set', 'Trái', 60],
        ['go', 0, -40],
        ['down'],
        ['go', 0, 80],
        ['up'],
        ['set', 'Trên', 80],
        ['set', 'Dưới', 40],
        ['set', 'Ngang', ['-', ['var', 'Phải'], ['var', 'Trái']]],
        ['set', 'Dọc', ['-', ['var', 'Trên'], ['var', 'Dưới']]],
        ['either', ['=', ['var', 'Ngang'], 0], [['either', ['>', ['var', 'Dọc'], 0], [['send', 'Chéo']], [['say', 'Thiếu chéo']]]], [['say', 'Lệch ngang']]],
      ],
      [3, ['receive', 'Hiện'], ['set', 'Số', ['var', 'Lệch']]],
      [1, ['receive', 'Hiện'], ['say', 'Hai thanh']],
      [3, ['flag'], ['go', -150, 90]],
      [
        0,
        ['receive', 'Chéo'],
        ['up'],
        ['go', -50, -30],
        ['down'],
        ['go', 50, 30],
        ['up'],
        ['go', -50, 30],
        ['down'],
        ['go', 50, -30],
        ['up'],
        ['set', 'Lệch', 2],
        ['send', 'Hiện'],
      ],
      [
        2,
        ['flag'],
        ['set', 'Giữ', 0],
        ['go', 0, -80],
        [
          'loop',
          [
            [
              'if',
              ['=', ['var', 'Khóa'], 0],
              [
                [
                  'either',
                  ['pressed'],
                  [
                    ['go', ['mx'], ['my']],
                    ['set', 'Giữ', 1],
                  ],
                  [
                    [
                      'if',
                      ['=', ['var', 'Giữ'], 1],
                      [
                        ['set', 'Khóa', 1],
                        ['set', 'Phải', ['pos']],
                        ['either', ['<', ['pos'], 20], [['say', 'Chưa kéo']], [['send', 'Kéo']]],
                      ],
                    ],
                  ],
                ],
              ],
            ],
          ],
        ],
      ],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Trái' && r[2] === 60),
      kind: 'variable',
      wrong: ['set', 'Trái', 50],
    }),
    expect: { x: 50, y: -30, startX: 0, Ngang: 0, Dọc: 40, Lệch: 2, Số: 2, lines: 4, say: 'Hai thanh', Phải: 60, Trái: 60, Khóa: 1 },
    criteria: [
      'Hai đầu ngang cách tâm bằng nhau',
      'Hai đầu dọc cách tâm khác nhau',
      'Cả hai thanh chéo được vẽ',
      'Diều giấy · lệch một đầu ngang',
      'Đổi đầu trái từ 60 thành 50 để thanh ngang mất cân.',
    ],
    hint: 'Lệch một đầu ngang:Đổi Trái từ 60 thành 50.',
    dense: true,
  },
  {
    id: 'S193',
    pen: true,
    pixar: [['but-ve', 'ong', '@hoa', 'the-so', 'dong-ho'], 'khu-vuon'],
    actors: ['Bút vẽ', 'Ong', 'Hoa', 'Thẻ số', 'Đồng hồ'],
    positions: [[0, 0], [130, 50], [-130, -30], [-150, 100], [150, 100]],
    sizes: [36, 36, 70, 36, 36],
    layers: [5, 4, 1, 2, 3],
    vars: ['Khóa', 'X', 'Y', 'R', 'Biên', 'Bụng', 'Cao', 'Trong', 'Ngoài', 'Số', 'Giờ', 'Giữ', 'i'],
    hiddenVars: ['Khóa', 'X', 'Y', 'Bụng', 'Cao', 'Giữ', 'i'],
    lists: { Cột: [-36, 0, 36, -18, 18], Hàng: [0, 0, 0, 24, 24] },
    dragActor: 2,
    guide: 'Kéo Hoa để đặt biên tổ. Thả ở x 40 thì ba ô kín. Thả ở x 28 thì còn một ô. Thả ở x 8 thì tổ trống.',
    gestures: [
      {
        kind: 'drag',
        path: [[-130, -30], [-40, -30], [40, -30]],
        expect: { Trong: 3, Ngoài: 2, Biên: 40, R: 12, lines: 3, x: 18, y: 32, say: 'Trong tổ', Số: 3, Giờ: 3, Khóa: 1 },
      },
      {
        kind: 'drag',
        path: [[-130, -30], [-50, -30], [28, -30]],
        expect: { Trong: 1, Ngoài: 4, Biên: 28, R: 12, lines: 1, x: 0, y: 8, say: 'Một ô', Số: 0, Giờ: 0, Khóa: 1 },
      },
      {
        kind: 'drag',
        path: [[-130, -30], [-60, -30], [8, -30]],
        expect: { Trong: 0, Ngoài: 5, Biên: 8, R: 12, lines: 0, x: 0, y: 0, say: 'Trống', Số: 0, Giờ: 0, Khóa: 1 },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Trong', 0], ['set', 'Ngoài', 0], ['set', 'Biên', 0], ['set', 'R', 12], ['set', 'Số', 0], ['set', 'Giờ', 0], ['clear'], ['up'], ['go', 0, 0], ['say', 'Kéo biên']],
      [3, ['receive', 'Đếm'], ['set', 'Số', ['var', 'Trong']]],
      [4, ['receive', 'Đếm'], ['set', 'Giờ', ['var', 'Trong']]],
      [1, ['flag'], ['go', 130, 50]],
      [1, ['receive', 'Đếm'], ['say', 'Trong tổ']],
      [
        0,
        ['receive', 'Ô'],
        ['set', 'Bụng', ['+', ['math', 'abs', ['var', 'X']], ['var', 'R']]],
        ['set', 'Cao', ['+', ['math', 'abs', ['var', 'Y']], ['var', 'R']]],
        [
          'either',
          ['hoặc', ['>', ['var', 'Bụng'], ['var', 'Biên']], ['>', ['var', 'Cao'], ['var', 'Biên']]],
          [['add', 'Ngoài', 1]],
          [['add', 'Trong', 1], ['go', ['var', 'X'], ['var', 'Y']], ['dir', 0], ['down'], ['move', 8], ['up']],
        ],
      ],
      [
        2,
        ['flag'],
        ['set', 'Giữ', 0],
        ['go', -130, -30],
        [
          'loop',
          [
            [
              'if',
              ['=', ['var', 'Khóa'], 0],
              [
                [
                  'either',
                  ['pressed'],
                  [
                    ['go', ['mx'], ['my']],
                    ['set', 'Giữ', 1],
                  ],
                  [
                    [
                      'if',
                      ['=', ['var', 'Giữ'], 1],
                      [
                        ['set', 'Khóa', 1],
                        ['set', 'Biên', ['pos']],
                        ['send', 'Xếp'],
                      ],
                    ],
                  ],
                ],
              ],
            ],
          ],
        ],
      ],
      [2, ['receive', 'Đếm'], ['wear', 'Hai']],
      [
        0,
        ['receive', 'Xếp'],
        ['set', 'i', 0],
        [
          'repeat',
          5,
          [
            ['add', 'i', 1],
            ['set', 'X', ['item', ['var', 'i'], 'Cột']],
            ['set', 'Y', ['item', ['var', 'i'], 'Hàng']],
            ['send', 'Ô'],
          ],
        ],
        [
          'either',
          ['=', ['var', 'Trong'], 3],
          [['say', 'Ba ô kín'], ['send', 'Đếm']],
          [['either', ['=', ['var', 'Trong'], 1], [['say', 'Một ô']], [['say', 'Trống']]]],
        ],
      ],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'R' && r[2] === 12),
      kind: 'variable',
      wrong: ['set', 'R', 20],
    }),
    expect: { Trong: 3, Ngoài: 2, Biên: 40, R: 12, lines: 3, x: 18, y: 32, say: 'Trong tổ', Số: 3, Giờ: 3, Khóa: 1 },
    criteria: [
      'Hàng sau lệch nửa ô so với hàng trước',
      'Ô chạm biên không được tính',
      'Ba ô kín nằm trọn trong tổ',
      'Tổ ong · thu hẹp biên',
      'Đổi bán kính ô từ 12 thành 20 để chỉ còn ô giữa.',
    ],
    hint: 'Thu hẹp biên:Đổi bán kính ô từ 12 thành 20.',
    printBreak: { 8: 3 },
  },
  {
    id: 'S211',
    pixar: [['the-so', 'ro-bot-nho'], 'bang-lop-hoc'],
    actors: ['Thẻ số', 'Rô-bốt'],
    positions: [[-80, 20], [120, -20]],
    sizes: [36, 36],
    layers: [2, 1],
    vars: ['Khóa', 'Kế'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Thẻ số. Cộng một vào 4 được số liền sau. Rô-bốt đặt thẻ đó vào chỗ trống bên phải.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['go', -80, 20], ['say', 'Chạm thẻ']],
      [
        0,
        ['click'],
        [
          'if',
          ['=', ['var', 'Khóa'], 0],
          [['set', 'Khóa', 1], ['set', 'Kế', ['+', 4, 1]], ['go', 40, 20], ['send', 'Đặt']],
        ],
      ],
      [1, ['receive', 'Đặt'], ['say', 'Chỗ trống']],
      [1, ['flag']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '+' && r[2] === 1),
      kind: 'variable',
      wrong: ['+', 4, 2],
    }),
    expect: { x: 40, y: 20, startX: -80, Kế: 5, Khóa: 1, say: 'Chỗ trống' },
    criteria: [
      'Số liền sau bằng gốc cộng một',
      'Thẻ được đặt sang chỗ trống',
      'Rô-bốt đọc khi thẻ đã tới',
      'Số liền sau · cộng thành 6',
      'Đổi số cộng từ 1 thành 2 để số kế thành 6.',
    ],
    hint: 'Cộng thành 6:Đổi số cộng từ 1 thành 2.',
  },
  {
    id: 'S218',
    pixar: [['the-so', 'tho'], 'lop-hoc'],
    actors: ['Thẻ số', 'Thỏ'],
    positions: [[-30, 10], [110, 30]],
    sizes: [36, 36],
    layers: [2, 1],
    vars: ['Khóa', 'Thẻ', 'Hàng', 'Giữ'],
    hiddenVars: ['Khóa', 'Giữ'],
    dragActor: 0,
    guide: 'Giữ thẻ rồi kéo ngang. Thả ở x 48 thì số là 4 và tổng ba hàng là 12. Thả ở x 24 thì tổng 6. Thả tại chỗ thì tổng 0.',
    gestures: [
      {
        kind: 'drag',
        path: [[-30, 10], [10, 10], [48, 10]],
        expect: { x: 48, y: 10, startX: -30, Thẻ: 4, Hàng: 12, Giữ: 1, Khóa: 1, say: 'Tổng 12' },
      },
      {
        kind: 'drag',
        path: [[-30, 10], [0, 10], [24, 10]],
        expect: { x: 24, y: 10, startX: -30, Thẻ: 2, Hàng: 6, Giữ: 1, Khóa: 1, say: 'Tổng 6' },
      },
      {
        kind: 'drag',
        path: [[-30, 10], [-10, 10], [0, 10]],
        expect: { x: 0, y: 10, startX: -30, Thẻ: 0, Hàng: 0, Giữ: 1, Khóa: 1, say: 'Tổng 0' },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Giữ', 0],
        ['set', 'Hàng', 0],
        ['go', -30, 10],
        ['say', 'Kéo thẻ'],
        [
          'loop',
          [
            [
              'if',
              ['=', ['var', 'Khóa'], 0],
              [
                [
                  'either',
                  ['pressed'],
                  [
                    ['go', ['mx'], 10],
                    ['set', 'Giữ', 1],
                  ],
                  [
                    [
                      'if',
                      ['=', ['var', 'Giữ'], 1],
                      [
                        ['set', 'Khóa', 1],
                        ['set', 'Thẻ', ['/', ['pos'], 12]],
                        ['set', 'Hàng', ['×', ['var', 'Thẻ'], 3]],
                        ['send', 'Đọc'],
                      ],
                    ],
                  ],
                ],
              ],
            ],
          ],
        ],
      ],
      [1, ['flag']],
      [1, ['receive', 'Đọc'], ['say', ['join', 'Tổng ', ['var', 'Hàng']]]],
      [0, ['flag']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '×' && r[2] === 3),
      kind: 'variable',
      wrong: ['×', ['var', 'Thẻ'], 2],
    }),
    expect: { x: 48, y: 10, startX: -30, Thẻ: 4, Hàng: 12, Giữ: 1, Khóa: 1, say: 'Tổng 12' },
    criteria: [
      'Chỗ thả chia 12 ra số trên thẻ',
      'Tổng bằng số trên thẻ nhân ba',
      'Thỏ đọc đúng tổng',
      'Gấp ba · nhân thành 2',
      'Đổi số hàng từ 3 thành 2 để tổng bị thiếu một hàng.',
    ],
    hint: 'Nhân thành 2:Đổi số hàng từ 3 thành 2.',
  },
  {
    id: 'S224',
    pixar: [['ech', 'ca', '@binh', '@nuoc'], 'ao-sen'],
    actors: ['Ếch', 'Cá', 'Bình', 'Giọt nước'],
    positions: [[-100, 30], [130, -40], [20, -50], [20, 50]],
    sizes: [36, 36, 70, 55],
    layers: [4, 3, 1, 2],
    vars: ['Khóa', 'Giây', 'Vạch', 'Vòi', 'Mực', 'Chạm', 'Lần'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Giọt nước để chọn số giây, rồi bấm Ếch. Bốn giây thì mực vượt vạch ở giây 3. Hai giây thì chưa tới. Bấm Ếch khi chưa chọn thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 3 }, { actor: 3 }, { actor: 3 }, { actor: 0 }],
        expect: { x: -100, y: 30, startX: -100, Giây: 4, Mực: 21, Chạm: 3, Lần: 3, Vòi: 7, Vạch: 20, Khóa: 1, say: 'Giây 3' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 3 }, { actor: 0 }],
        expect: { x: -100, y: 30, startX: -100, Giây: 2, Mực: 14, Chạm: 0, Lần: 2, Vòi: 7, Vạch: 20, Khóa: 1, say: 'Chưa tới' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { x: -100, y: 30, startX: -100, Giây: 0, Mực: 0, Chạm: 0, Lần: 0, Vòi: 7, Vạch: 20, Khóa: 0, say: 'Chưa chọn' },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Giây', 0],
        ['set', 'Vạch', 20],
        ['set', 'Vòi', 7],
        ['set', 'Mực', 0],
        ['set', 'Chạm', 0],
        ['set', 'Lần', 0],
        ['say', 'Chọn giây'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['var', 'Giây'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Rót']]]],
        ],
      ],
      [
        0,
        ['receive', 'Rót'],
        [
          'repeat',
          ['var', 'Giây'],
          [
            [
              'if',
              ['=', ['var', 'Chạm'], 0],
              [
                ['add', 'Mực', ['var', 'Vòi']],
                ['add', 'Lần', 1],
                ['if', ['>', ['var', 'Mực'], ['var', 'Vạch']], [['set', 'Chạm', ['var', 'Lần']]]],
              ],
            ],
          ],
        ],
        ['either', ['>', ['var', 'Chạm'], 0], [['send', 'Báo']], [['say', 'Chưa tới']]],
      ],
      [1, ['receive', 'Báo'], ['say', ['join', 'Giây ', ['var', 'Chạm']]]],
      [2, ['flag'], ['go', 20, -50]],
      [3, ['flag'], ['wear', 'Một']],
      [3, ['receive', 'Báo'], ['wear', 'Hai']],
      [3, ['click'], ['add', 'Giây', 1]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Vòi' && r[2] === 7),
      kind: 'variable',
      wrong: ['set', 'Vòi', 5],
    }),
    expect: { x: -100, y: 30, startX: -100, Giây: 4, Mực: 21, Chạm: 3, Lần: 3, Vòi: 7, Vạch: 20, Khóa: 1, say: 'Giây 3' },
    criteria: [
      'Mỗi giây mực tăng đúng lượng vòi',
      'Chỉ ghi giây đầu tiên vượt vạch',
      'Cá đọc đúng giây đó',
      'Vòi nhỏ · mỗi giây chỉ 5',
      'Đổi lượng mỗi giây từ 7 thành 5 để bốn giây chưa vượt vạch.',
    ],
    hint: 'Mỗi giây chỉ 5:Đổi Vòi từ 7 thành 5.',
  },
  {
    id: 'S233',
    pixar: [['the-so', 'ro-bot-nho', 'dong-ho', 'ban-nho'], 'phong-thi-nghiem'],
    actors: ['Thẻ số', 'Rô-bốt', 'Đồng hồ', 'Bạn nhỏ'],
    positions: [[-40, 30], [120, 40], [-150, 90], [130, -50]],
    sizes: [36, 36, 36, 36],
    layers: [4, 3, 2, 1],
    vars: ['Khóa', 'Nhân', 'Gốc', 'Số', 'Lần', 'Vòng', 'Tổng', 'Giờ'],
    hiddenVars: ['Khóa'],
    lists: { Dãy: [] },
    guide: 'Bấm Bạn nhỏ để nhân 3, hoặc bấm Đồng hồ để nhân 9, rồi bấm Thẻ số. Nhân 3 thì lần 4 quay lại. Nhân 9 thì lần 2. Chưa chọn thì thẻ nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 0 }],
        expect: {
          Số: 2,
          Lần: 4,
          Vòng: 4,
          Tổng: 20,
          Nhân: 3,
          Gốc: 2,
          Giờ: 4,
          x: 20,
          y: 30,
          startX: -40,
          list: '6,8,4,2',
          Khóa: 1,
          say: 'Lần 4',
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 0 }],
        expect: {
          Số: 2,
          Lần: 2,
          Vòng: 2,
          Tổng: 10,
          Nhân: 9,
          Gốc: 2,
          Giờ: 2,
          x: -10,
          y: 30,
          startX: -40,
          list: '8,2',
          Khóa: 1,
          say: 'Lần 2',
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: {
          Số: 2,
          Lần: 0,
          Vòng: 0,
          Tổng: 0,
          Nhân: 0,
          Gốc: 2,
          Giờ: 0,
          x: -40,
          y: 30,
          startX: -40,
          list: '',
          Khóa: 0,
          say: 'Chưa chọn',
        },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Nhân', 0],
        ['set', 'Gốc', 2],
        ['set', 'Số', 2],
        ['set', 'Lần', 0],
        ['set', 'Vòng', 0],
        ['set', 'Tổng', 0],
        ['set', 'Giờ', 0],
        ['wipe', 'Dãy'],
        ['go', -40, 30],
        ['say', 'Chọn số nhân'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['var', 'Nhân'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Nhân']]]],
        ],
      ],
      [
        0,
        ['receive', 'Nhân'],
        [
          'repeat',
          8,
          [
            [
              'if',
              ['=', ['var', 'Vòng'], 0],
              [
                ['set', 'Số', ['mod', ['×', ['var', 'Số'], ['var', 'Nhân']], 10]],
                ['add', 'Lần', 1],
                ['add', 'Tổng', ['var', 'Số']],
                ['push', ['var', 'Số'], 'Dãy'],
                ['dx', 15],
                ['if', ['=', ['var', 'Số'], ['var', 'Gốc']], [['set', 'Vòng', ['var', 'Lần']]]],
              ],
            ],
          ],
        ],
        ['either', ['>', ['var', 'Vòng'], 0], [['send', 'Khoanh']], [['say', 'Chưa quay']]],
      ],
      [1, ['receive', 'Khoanh'], ['wear', 'Hai'], ['say', 'Khoanh']],
      [2, ['receive', 'Khoanh'], ['set', 'Giờ', ['var', 'Vòng']], ['say', ['join', 'Lần ', ['var', 'Vòng']]]],
      [3, ['flag'], ['wear', 'Một'], ['go', 130, -50]],
      [3, ['receive', 'Khoanh'], ['wear', 'Hai']],
      [3, ['click'], ['set', 'Nhân', 3]],
      [2, ['click'], ['set', 'Nhân', 9]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Gốc' && r[2] === 2),
      kind: 'variable',
      wrong: ['set', 'Gốc', 4],
    }),
    expect: {
      Số: 2,
      Lần: 4,
      Vòng: 4,
      Tổng: 20,
      Nhân: 3,
      Gốc: 2,
      Giờ: 4,
      x: 20,
      y: 30,
      startX: -40,
      list: '6,8,4,2',
      Khóa: 1,
      say: 'Lần 4',
    },
    criteria: [
      'Mỗi lần chỉ giữ hàng đơn vị',
      'Dừng khi chữ số cuối trở lại gốc',
      'Đồng hồ khoanh đúng lần quay lại',
      'Chữ số cuối · gốc thành 4',
      'Đổi gốc từ 2 thành 4 để dừng sớm một lần.',
    ],
    hint: 'Gốc thành 4:Đổi Gốc từ 2 thành 4.',
    dense: true,
    printBreak: { 2: 2 },
  },
  {
    id: 'S243',
    pixar: [['the-so', 'cao', 'dong-ho', 'ban-nho', 'ro-bot-nho'], 'thu-vien'],
    actors: ['Thẻ số', 'Cáo', 'Đồng hồ', 'Bạn nhỏ', 'Rô-bốt'],
    positions: [[-20, 20], [120, 40], [-160, 90], [40, -60], [150, -40]],
    sizes: [36, 36, 36, 36, 36],
    layers: [5, 4, 3, 2, 1],
    vars: ['Khóa', 'Sàn', 'Chia', 'Dư', 'i', 'M', 'R', 'Giữ', 'Bỏ', 'Trúng', 'Loại', 'Số', 'Giờ', 'Thẻ'],
    hiddenVars: ['Khóa', 'i', 'M', 'R'],
    lists: { Dãy: [], Lớn: [], Khớp: [] },
    guide: 'Bấm Thẻ số để mở hai gợi ý. Trước hết loại số không lớn hơn 13. Trong số còn lại chỉ giữ số chia 5 dư 4. Còn một số thì đó là thẻ bí mật.',
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Sàn', 13],
        ['set', 'Chia', 5],
        ['set', 'Dư', 4],
        ['set', 'Giữ', 0],
        ['set', 'Bỏ', 0],
        ['set', 'Trúng', 0],
        ['set', 'Loại', 0],
        ['set', 'Số', 0],
        ['wipe', 'Dãy'],
        ['wipe', 'Lớn'],
        ['wipe', 'Khớp'],
        ['push', 9, 'Dãy'],
        ['push', 12, 'Dãy'],
        ['push', 14, 'Dãy'],
        ['push', 15, 'Dãy'],
        ['push', 18, 'Dãy'],
        ['push', 21, 'Dãy'],
        ['say', 'Mở gợi ý'],
      ],
      [0, ['click'], ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Lọc']]]],
      [
        0,
        ['receive', 'Lọc'],
        ['set', 'i', 1],
        [
          'repeat',
          ['length', 'Dãy'],
          [
            ['set', 'M', ['item', ['var', 'i'], 'Dãy']],
            [
              'either',
              ['>', ['var', 'M'], ['var', 'Sàn']],
              [['push', ['var', 'M'], 'Lớn'], ['add', 'Giữ', 1]],
              [['add', 'Bỏ', 1]],
            ],
            ['add', 'i', 1],
          ],
        ],
        ['set', 'i', 1],
        [
          'repeat',
          ['length', 'Lớn'],
          [
            ['set', 'M', ['item', ['var', 'i'], 'Lớn']],
            ['set', 'R', ['mod', ['var', 'M'], ['var', 'Chia']]],
            [
              'either',
              ['=', ['var', 'R'], ['var', 'Dư']],
              [['push', ['var', 'M'], 'Khớp'], ['add', 'Trúng', 1]],
              [['add', 'Loại', 1]],
            ],
            ['add', 'i', 1],
          ],
        ],
        [
          'either',
          ['=', ['length', 'Khớp'], 1],
          [['set', 'Số', ['item', 1, 'Khớp']], ['send', 'Hiện']],
          [['say', 'Còn thiếu']],
        ],
      ],
      [1, ['flag'], ['go', 120, 40]],
      [1, ['receive', 'Hiện'], ['say', ['join', 'Số ', ['var', 'Số']]]],
      [2, ['receive', 'Hiện'], ['set', 'Giờ', ['var', 'Số']]],
      [3, ['receive', 'Hiện'], ['wear', 'Hai']],
      [4, ['receive', 'Hiện'], ['set', 'Thẻ', ['var', 'Số']]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Sàn' && r[2] === 13),
      kind: 'condition',
      wrong: ['set', 'Sàn', 16],
    }),
    expect: {
      Sàn: 13,
      Chia: 5,
      Dư: 4,
      Giữ: 4,
      Bỏ: 2,
      Trúng: 1,
      Loại: 3,
      Số: 14,
      Giờ: 14,
      Thẻ: 14,
      list: '9,12,14,15,18,21',
      Khóa: 1,
      say: 'Số 14',
    },
    criteria: [
      'Bước một chỉ giữ số lớn hơn sàn',
      'Bước hai chỉ giữ số chia 5 dư 4',
      'Còn một số thì hiện số bí mật',
      'Thẻ bí ẩn · sàn quá cao',
      'Đổi sàn từ 13 thành 16 để không còn số nào khớp cả hai gợi ý.',
    ],
    hint: 'Sàn quá cao:Đổi Sàn từ 13 thành 16.',
    printBreak: { 2: 4 },
  },
  {
    id: 'S261',
    pixar: [['den', 'ban-nho', '@moc'], 'san-choi'],
    actors: ['Đèn', 'Bạn nhỏ', 'Mốc vàng'],
    positions: [[-30, 40], [20, 90], [20, 40]],
    sizes: [36, 36, 150],
    layers: [3, 2, 1],
    vars: [],
    dragActor: 0,
    guide: 'Đèn đang ngoài vòng. Giữ đèn kéo ngang. Thả ở x 10 hoặc đúng mốc thì trong vùng. Thả ở x 50 thì ngoài vòng.',
    gestures: [
      {
        kind: 'drag',
        path: [[-30, 40], [-10, 40], [10, 40]],
        expect: { x: 10, y: 40, startX: -30, wear: 1, say: 'Trong vùng' },
      },
      {
        kind: 'drag',
        path: [[-30, 40], [0, 40], [20, 40]],
        expect: { x: 20, y: 40, startX: -30, wear: 1, say: 'Trong vùng' },
      },
      {
        kind: 'drag',
        path: [[-30, 40], [10, 40], [50, 40]],
        expect: { x: 50, y: 40, startX: -30, wear: 1, say: 'Ngoài vòng' },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['go', -30, 40],
        [
          'loop',
          [
            [
              'either',
              ['pressed'],
              [['go', ['mx'], 40]],
              [
                [
                  'either',
                  ['<', ['distance', 'Mốc vàng'], 25],
                  [['say', 'Trong vùng']],
                  [['say', 'Ngoài vòng']],
                ],
              ],
            ],
          ],
        ],
      ],
      [1, ['flag']],
      [2, ['flag']],
      [0, ['flag']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '<' && r[2] === 25),
      kind: 'variable',
      wrong: ['<', ['distance', 'Mốc vàng'], 5],
    }),
    expect: { x: 10, y: 40, startX: -30, wear: 1, say: 'Trong vùng' },
    criteria: [
      'Kéo gần mốc thì đèn báo trong vùng',
      'Kéo đúng tâm mốc cũng còn trong vùng',
      'Kéo xa mốc thì đèn báo ngoài vòng',
      'Vùng sáng · bán kính co lại',
      'Đổi bán kính từ 25 thành 5 để điểm x 10 ra ngoài vòng.',
    ],
    hint: 'Bán kính co lại:Đổi bán kính từ 25 thành 5.',
  },
  {
    id: 'S268',
    pixar: [['xe-nho', 'den', '@dich'], 'duong-pho'],
    actors: ['Xe nhỏ', 'Đèn', 'Vạch đích'],
    positions: [[-90, 0], [-150, 50], [40, 0]],
    sizes: [36, 36, 36],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Dừng', 'i', 'Vị'],
    hiddenVars: ['Khóa', 'i', 'Vị'],
    lists: { Dãy: [] },
    guide: 'Bấm Xe nhỏ khi đèn đỏ. Xe có tâm nhỏ hơn 40 đang trước vạch thì được đếm là dừng. Xe đã qua vạch không cộng. Đèn đọc số xe dừng.',
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Dừng', 0],
        ['wipe', 'Dãy'],
        ['push', 10, 'Dãy'],
        ['push', 70, 'Dãy'],
        ['push', -20, 'Dãy'],
        ['say', 'Bật đỏ'],
      ],
      [0, ['click'], ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'So']]]],
      [
        0,
        ['receive', 'So'],
        ['set', 'i', 1],
        [
          'repeat',
          3,
          [
            ['set', 'Vị', ['item', ['var', 'i'], 'Dãy']],
            ['if', ['<', ['var', 'Vị'], 40], [['add', 'Dừng', 1]]],
            ['add', 'i', 1],
          ],
        ],
        ['send', 'Đỏ'],
      ],
      [1, ['receive', 'Đỏ'], ['wear', 'Hai'], ['say', ['join', 'Dừng ', ['var', 'Dừng']]]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '<' && r[2] === 40),
      kind: 'condition',
      wrong: ['<', ['var', 'Vị'], 0],
    }),
    expect: { Dừng: 2, Khóa: 1, list: '10,70,-20', say: 'Dừng 2', x: -90, startX: -90 },
    criteria: [
      'Chỉ xe trước vạch được cộng',
      'Xe đã qua vạch không được cộng',
      'Đèn đọc đúng số xe dừng',
      'Đèn đỏ · vạch lùi về 0',
      'Đổi mốc so sánh từ 40 thành 0 để chỉ còn xe âm được đếm.',
    ],
    hint: 'Vạch lùi về 0:Đổi mốc 40 thành 0.',
  },
  {
    id: 'S274',
    pixar: [['ban-nho', 'ro-bot-nho', '@thu', '@tem'], 'nha-ga'],
    actors: ['Bạn nhỏ', 'Rô-bốt', 'Lá thư', 'Tem'],
    positions: [[-60, 30], [110, 20], [10, -20], [-60, -70]],
    sizes: [36, 36, 70, 80],
    layers: [4, 3, 2, 1],
    vars: ['Khóa', 'Cân', 'Tổng', 'Thiếu', 'Phí', 'i', 'Số'],
    hiddenVars: ['Khóa', 'i'],
    lists: { Dãy: [] },
    guide: 'Bấm Tem để dán lần lượt 10, 5 và 5, rồi bấm Bạn nhỏ. Ba tem thì thiếu 4. Hai tem thì thiếu 9. Chưa dán thì bạn nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 3 }, { actor: 3 }, { actor: 0 }],
        expect: { x: -60, startX: -60, Cân: 4, Tổng: 20, Phí: 24, Thiếu: 4, Số: 4, i: 3, Khóa: 1, say: 'Thiếu 4', list: '10,5,5' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 3 }, { actor: 0 }],
        expect: { x: -60, startX: -60, Cân: 4, Tổng: 15, Phí: 24, Thiếu: 9, Số: 9, i: 2, Khóa: 1, say: 'Thiếu 9', list: '10,5,5' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { x: -60, startX: -60, Cân: 4, Tổng: 0, Phí: 0, Thiếu: 0, Số: 0, i: 0, Khóa: 0, say: 'Chưa dán', list: '10,5,5' },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Cân', 4],
        ['set', 'Tổng', 0],
        ['set', 'Thiếu', 0],
        ['set', 'Phí', 0],
        ['set', 'i', 0],
        ['set', 'Số', 0],
        ['wipe', 'Dãy'],
        ['push', 10, 'Dãy'],
        ['push', 5, 'Dãy'],
        ['push', 5, 'Dãy'],
        ['say', 'Dán tem'],
      ],
      [
        3,
        ['click'],
        ['add', 'i', 1],
        ['if', ['<', ['var', 'i'], 4], [['add', 'Tổng', ['item', ['var', 'i'], 'Dãy']]]],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['var', 'i'], 0],
          [['say', 'Chưa dán']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Tính']]]],
        ],
      ],
      [
        0,
        ['receive', 'Tính'],
        ['set', 'Phí', ['×', ['var', 'Cân'], 6]],
        [
          'either',
          ['<', ['var', 'Tổng'], ['var', 'Phí']],
          [['set', 'Thiếu', ['-', ['var', 'Phí'], ['var', 'Tổng']]], ['send', 'Thiếu']],
          [['say', 'Đủ tem']],
        ],
      ],
      [2, ['flag'], ['wear', 'Một']],
      [2, ['receive', 'Thiếu'], ['wear', 'Hai'], ['say', ['join', 'Thiếu ', ['var', 'Thiếu']]]],
      [1, ['receive', 'Thiếu'], ['set', 'Số', ['var', 'Thiếu']]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Cân' && r[2] === 4),
      kind: 'variable',
      wrong: ['set', 'Cân', 6],
    }),
    expect: { x: -60, startX: -60, Cân: 4, Tổng: 20, Phí: 24, Thiếu: 4, Số: 4, i: 3, Khóa: 1, say: 'Thiếu 4', list: '10,5,5' },
    criteria: [
      'Tem dán lần lượt 10, 5 rồi 5',
      'Phí bằng cân nặng nhân 6',
      'Thư hiện phần tem còn thiếu',
      'Thư đủ tem · cân thành 6',
      'Đổi cân từ 4 thành 6 để phí tăng và thiếu nhiều hơn.',
    ],
    hint: 'Cân thành 6:Đổi Cân từ 4 thành 6.',
  },
  {
    id: 'S283',
    pixar: [['mam-cay', 'ong', 'the-so', '@nuoc'], 'khu-vuon'],
    actors: ['Mầm cây', 'Ong', 'Thẻ số', 'Giọt nước'],
    positions: [[-20, -10], [120, 40], [150, -70], [40, 50]],
    sizes: [36, 36, 36, 55],
    layers: [4, 3, 2, 1],
    vars: ['Khóa', 'Khô', 'Ướt', 'Héo', 'Xanh', 'Mưa', 'Ẩm', 'i', 'Số'],
    hiddenVars: ['Khóa', 'i'],
    lists: { Dãy: [] },
    guide: 'Bấm Giọt nước để thêm ẩm 20, bấm Thẻ số để thêm ẩm 50, rồi bấm Mầm cây. Hai giọt và hai thẻ thì héo 2. Một giọt một thẻ thì chưa lại. Chưa chỉnh thì mầm nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 3 }, { actor: 2 }, { actor: 2 }, { actor: 0 }],
        expect: {
          x: -20,
          y: -10,
          startX: -20,
          Khô: 30,
          Ướt: 70,
          Héo: 2,
          Xanh: 2,
          Mưa: 0,
          Ẩm: 50,
          Số: 2,
          wear: 1,
          Khóa: 1,
          say: 'Héo 2',
          list: '20,20,50,50',
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 2 }, { actor: 0 }],
        expect: {
          x: -20,
          y: -10,
          startX: -20,
          Héo: 1,
          Xanh: 1,
          Mưa: 0,
          Ẩm: 50,
          Số: 0,
          wear: 1,
          Khóa: 1,
          say: 'Chưa lại',
          list: '20,50',
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: {
          x: -20,
          y: -10,
          startX: -20,
          Héo: 0,
          Xanh: 0,
          Mưa: 0,
          Số: 0,
          wear: 1,
          Khóa: 0,
          say: 'Chưa chỉnh',
          list: '',
        },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Khô', 30],
        ['set', 'Ướt', 70],
        ['set', 'Héo', 0],
        ['set', 'Xanh', 0],
        ['set', 'Mưa', 0],
        ['set', 'Số', 0],
        ['wipe', 'Dãy'],
        ['wear', 'Một'],
        ['say', 'Chỉnh độ ẩm'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['length', 'Dãy'], 0],
          [['say', 'Chưa chỉnh']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Tưới']]]],
        ],
      ],
      [
        0,
        ['receive', 'Tưới'],
        ['set', 'i', 1],
        [
          'repeat',
          ['length', 'Dãy'],
          [
            ['set', 'Ẩm', ['item', ['var', 'i'], 'Dãy']],
            [
              'either',
              ['<', ['var', 'Ẩm'], ['var', 'Khô']],
              [['wear', 'Ba'], ['add', 'Héo', 1]],
              [
                [
                  'either',
                  ['>', ['var', 'Ẩm'], ['var', 'Ướt']],
                  [['wear', 'Hai'], ['add', 'Mưa', 1]],
                  [['wear', 'Một'], ['add', 'Xanh', 1]],
                ],
              ],
            ],
            ['add', 'i', 1],
          ],
        ],
        ['either', ['=', ['var', 'Xanh'], 2], [['send', 'Xanh']], [['say', 'Chưa lại']]],
      ],
      [1, ['receive', 'Xanh'], ['say', ['join', 'Héo ', ['var', 'Héo']]]],
      [2, ['receive', 'Xanh'], ['set', 'Số', ['var', 'Héo']]],
      [3, ['receive', 'Xanh'], ['wear', 'Hai']],
      [3, ['click'], ['push', 20, 'Dãy']],
      [2, ['click'], ['push', 50, 'Dãy']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Khô' && r[2] === 30),
      kind: 'variable',
      wrong: ['set', 'Khô', 60],
    }),
    expect: {
      x: -20,
      y: -10,
      startX: -20,
      Khô: 30,
      Ướt: 70,
      Héo: 2,
      Xanh: 2,
      Mưa: 0,
      Ẩm: 50,
      Số: 2,
      wear: 1,
      Khóa: 1,
      say: 'Héo 2',
      list: '20,20,50,50',
    },
    criteria: [
      'Dưới ngưỡng khô thì lá héo',
      'Trên ngưỡng ướt thì lá đổi dáng khác',
      'Khoảng giữa đưa lá về xanh và được đếm',
      'Ba màu lá · khô từ 60',
      'Đổi ngưỡng khô từ 30 thành 60 để lần xanh bị tính nhầm thành héo.',
    ],
    hint: 'Khô từ 60:Đổi Khô từ 30 thành 60.',
    dense: true,
    printBreak: { 2: 3 },
  },
  {
    id: 'S293',
    pixar: [['den', 'ban-nho', 'dong-ho', 'the-so', '@cong'], 'thanh-pho-dem'],
    actors: ['Đèn', 'Bạn nhỏ', 'Đồng hồ', 'Thẻ số', 'Công tắc'],
    positions: [[-40, 30], [40, -20], [-150, 90], [140, 90], [90, 20]],
    sizes: [36, 36, 36, 36, 65],
    layers: [5, 4, 3, 2, 1],
    vars: ['Khóa', 'Chế', 'Sáng', 'Cuối', 'Lý', 'i', 'T', 'N', 'H', 'Giờ', 'Số'],
    hiddenVars: ['Khóa', 'i', 'T', 'N', 'H'],
    lists: { Trời: [1, 0, 1, 1], Người: [1, 1, 0, 1], Tay: [1, 0, 0, 0], Dãy: [] },
    guide: 'Bấm Công tắc rồi bấm Đèn: chỉ một lúc trời tối, có người và không tắt tay. Bấm Bạn nhỏ rồi bấm Đèn thì bỏ qua tay, có hai lúc. Chưa chọn thì đèn nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 4 }, { actor: 0 }],
        expect: {
          x: -40,
          y: 30,
          startX: -40,
          Chế: 1,
          Sáng: 1,
          Cuối: 1,
          Lý: 1,
          Giờ: 1,
          Số: 1,
          wear: 2,
          list: '4,3,2,1',
          Khóa: 1,
          say: 'Tối và có người',
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 1 }, { actor: 0 }],
        expect: {
          x: -40,
          y: 30,
          startX: -40,
          Chế: 0,
          Sáng: 2,
          Cuối: 1,
          Lý: 1,
          Giờ: 0,
          Số: 0,
          wear: 2,
          list: '1,3,2,1',
          Khóa: 1,
          say: 'Hai lúc',
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: {
          x: -40,
          y: 30,
          startX: -40,
          Chế: -1,
          Sáng: 0,
          Cuối: 0,
          Giờ: 0,
          Số: 0,
          wear: 1,
          list: '',
          Khóa: 0,
          say: 'Chưa chọn',
        },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Chế', -1],
        ['set', 'Sáng', 0],
        ['set', 'Cuối', 0],
        ['set', 'Giờ', 0],
        ['set', 'Số', 0],
        ['wipe', 'Dãy'],
        ['wear', 'Một'],
        ['say', 'Chọn chế độ'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['<', ['var', 'Chế'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Chạy']]]],
        ],
      ],
      [1, ['receive', 'Bảng'], ['say', 'Tối và có người']],
      [2, ['receive', 'Bảng'], ['set', 'Giờ', ['var', 'Sáng']]],
      [3, ['receive', 'Bảng'], ['set', 'Số', ['var', 'Cuối']]],
      [4, ['receive', 'Tắt'], ['say', 'Sai chế độ']],
      [
        0,
        ['receive', 'Chạy'],
        ['set', 'i', 1],
        [
          'repeat',
          4,
          [
            ['set', 'T', ['item', ['var', 'i'], 'Trời']],
            ['set', 'N', ['item', ['var', 'i'], 'Người']],
            ['set', 'H', ['item', ['var', 'i'], 'Tay']],
            ['set', 'Lý', 1],
            ['if', ['=', ['var', 'N'], 0], [['set', 'Lý', 2]]],
            ['if', ['=', ['var', 'T'], 0], [['set', 'Lý', 3]]],
            ['if', ['=', ['var', 'Chế'], 1], [['if', ['=', ['var', 'H'], 1], [['set', 'Lý', 4]]]]],
            ['if', ['=', ['var', 'Lý'], 1], [['add', 'Sáng', 1]]],
            ['set', 'Cuối', ['var', 'Lý']],
            ['push', ['var', 'Lý'], 'Dãy'],
            ['add', 'i', 1],
          ],
        ],
        [
          'either',
          ['=', ['var', 'Sáng'], 2],
          [['wear', 'Hai'], ['say', 'Hai lúc']],
          [
            [
              'either',
              ['=', ['var', 'Cuối'], 1],
              [['wear', 'Hai'], ['send', 'Bảng']],
              [['wear', 'Một'], ['send', 'Tắt']],
            ],
          ],
        ],
      ],
      [4, ['click'], ['set', 'Chế', 1]],
      [1, ['click'], ['set', 'Chế', 0]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '=' && Array.isArray(r[1]) && r[1][1] === 'Cuối' && r[2] === 1),
      kind: 'condition',
      wrong: ['=', ['var', 'Cuối'], 4],
    }),
    expect: {
      x: -40,
      y: 30,
      startX: -40,
      Chế: 1,
      Sáng: 1,
      Cuối: 1,
      Lý: 1,
      Giờ: 1,
      Số: 1,
      wear: 2,
      list: '4,3,2,1',
      Khóa: 1,
      say: 'Tối và có người',
    },
    criteria: [
      'Có kiểm tra tay thì tắt tay làm đèn không sáng',
      'Bỏ qua tay thì có hai lúc đèn sáng',
      'Chưa chọn chế độ thì đèn nhắc',
      'Mạch đèn · chốt cuối sai',
      'Đổi mốc cuối từ 1 thành 4 để lúc sáng đúng bị coi là tắt.',
    ],
    hint: 'Chốt cuối sai:Đổi mốc cuối từ 1 thành 4.',
    printBreak: { 6: 3 },
  },
  {
    id: 'S311',
    pixar: [['ech', 'ca', '@la'], 'ao-sen'],
    actors: ['Ếch', 'Cá', 'Lá sen'],
    positions: [[-40, -30], [120, -30], [-40, 70]],
    sizes: [36, 36, 80],
    layers: [3, 2, 1],
    vars: ['Gần', 'Xa'],
    hiddenVars: ['Gần', 'Xa'],
    guide: 'Bấm Lá sen nếu lá gần hơn cá: ếch so 100 với 160 rồi nhảy tới lá. Bấm Cá thì ếch đứng yên và nói chỉ lá gần.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }],
        expect: { x: -40, y: 70, startX: -40, Gần: 0, Xa: 0, dir: 90, say: 'Tới gần' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 1 }],
        expect: { x: -40, y: -30, startX: -40, Gần: 0, Xa: 0, dir: 90, say: 'Chỉ lá gần' },
      },
    ],
    scripts: [
      [0, ['flag'], ['go', -40, -30], ['say', 'Chọn lá']],
      [
        2,
        ['click'],
        ['either', ['<', 100, 160], [['send', 'Nhảy']], [['send', 'Chỉ']]],
      ],
      [1, ['click'], ['send', 'Chỉ']],
      [0, ['receive', 'Nhảy'], ['go', -40, 70], ['say', 'Tới gần']],
      [0, ['receive', 'Chỉ'], ['say', 'Chỉ lá gần']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '<' && r[1] === 100 && r[2] === 160),
      kind: 'condition',
      wrong: ['>', 100, 160],
    }),
    expect: { x: -40, y: 70, startX: -40, Gần: 0, Xa: 0, dir: 90, say: 'Tới gần' },
    criteria: [
      'Ếch so hai khoảng trước khi nhảy',
      'Ếch tới lá gần hơn khi so đúng',
      'Ếch đứng yên nếu chọn chỗ xa',
      'Chọn lá gần · đảo dấu',
      'Đổi so sánh nhỏ hơn thành lớn hơn để ếch chỉ lá mà không nhảy.',
    ],
    hint: 'Đảo dấu:Đổi nhỏ hơn thành lớn hơn.',
  },
  {
    id: 'S321',
    pixar: [['ban-nho', 'tho', '@bong'], 'san-choi'],
    actors: ['Bạn nhỏ', 'Thỏ', 'Bóng'],
    positions: [[-40, 20], [80, 40], [0, -30]],
    sizes: [36, 36, 55],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Sát', 'Lần', 'Giữ', 'Điểm'],
    hiddenVars: ['Khóa', 'Giữ'],
    dragActor: 2,
    guide: 'Giữ bóng rồi kéo ngang và thả. Thả ở x 4 thì lệch 4, điểm 6. Thả đúng tâm thì điểm 10. Thả ở x 30 thì điểm âm.',
    gestures: [
      {
        kind: 'drag',
        path: [[0, -30], [2, -30], [4, -30]],
        expect: { x: -40, y: 20, startX: -40, Sát: 4, Lần: 1, Điểm: 6, Giữ: 1, Khóa: 1, say: 'Điểm 6' },
      },
      {
        kind: 'drag',
        path: [[0, -30], [-2, -30], [0, -30]],
        expect: { x: -40, y: 20, startX: -40, Sát: 0, Lần: 1, Điểm: 10, Giữ: 1, Khóa: 1, say: 'Điểm 10' },
      },
      {
        kind: 'drag',
        path: [[0, -30], [10, -30], [30, -30]],
        expect: { x: -40, y: 20, startX: -40, Sát: 30, Lần: 1, Điểm: -20, Giữ: 1, Khóa: 1, say: 'Điểm -20' },
      },
    ],
    scripts: [
      [
        2,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Giữ', 0],
        ['set', 'Lần', 0],
        ['go', 0, -30],
        ['say', 'Chạm tâm'],
        [
          'loop',
          [
            [
              'if',
              ['=', ['var', 'Khóa'], 0],
              [
                [
                  'either',
                  ['pressed'],
                  [['go', ['mx'], -30], ['set', 'Giữ', 1]],
                  [
                    [
                      'if',
                      ['=', ['var', 'Giữ'], 1],
                      [
                        ['set', 'Khóa', 1],
                        ['set', 'Sát', ['math', 'abs', ['pos']]],
                        ['set', 'Điểm', ['-', 10, ['var', 'Sát']]],
                        ['set', 'Lần', 1],
                        ['say', ['join', 'Điểm ', ['var', 'Điểm']]],
                      ],
                    ],
                  ],
                ],
              ],
            ],
          ],
        ],
      ],
      [0, ['flag']],
      [1, ['flag']],
      [2, ['flag']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '-' && r[1] === 10),
      kind: 'variable',
      wrong: ['-', 0, ['var', 'Sát']],
    }),
    expect: { x: -40, y: 20, startX: -40, Sát: 4, Lần: 1, Điểm: 6, Giữ: 1, Khóa: 1, say: 'Điểm 6' },
    criteria: [
      'Độ lệch là khoảng từ bóng tới tâm',
      'Điểm bằng 10 trừ độ lệch đó',
      'Thả càng xa tâm thì điểm càng thấp',
      'Chạm đúng lúc · trừ nhầm không',
      'Đổi số trừ từ 10 thành 0 để điểm bị âm dù bóng ở gần tâm.',
    ],
    hint: 'Trừ nhầm không:Đổi số trừ từ 10 thành 0.',
  },
  {
    id: 'S328',
    pixar: [['gio-sao', '@qua', 'ban-nho'], 'khu-vuon'],
    actors: ['Giỏ sao', 'Quả', 'Bạn nhỏ'],
    positions: [[20, -30], [-40, 60], [110, 30]],
    sizes: [36, 50, 36],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Gió', 'Giỏ', 'Chỗ', 'Bước', 'Hụt', 'Giữ', 'i'],
    hiddenVars: ['Khóa', 'Giữ', 'i'],
    dragActor: 0,
    guide: 'Kéo giỏ rồi thả. Quả đi từ -40, mỗi bước cộng gió 10, ba bước thì dừng ở -10. Thả giỏ ở -10 thì đỡ được. Thả ở 20 thì hụt 30. Thả ở 50 thì hụt 60.',
    gestures: [
      {
        kind: 'drag',
        path: [[20, -30], [0, -30], [-10, -30]],
        expect: { x: -10, y: -30, startX: 20, Gió: 10, Giỏ: -10, Chỗ: -10, Bước: 3, Hụt: 0, Giữ: 1, Khóa: 1, say: 'Đỡ được', other: -10 },
      },
      {
        kind: 'drag',
        path: [[20, -30], [0, -30], [20, -30]],
        expect: { x: 20, y: -30, startX: 20, Gió: 10, Giỏ: 20, Chỗ: -10, Bước: 3, Hụt: 30, Giữ: 1, Khóa: 1, say: 'Hụt 30', other: -10 },
      },
      {
        kind: 'drag',
        path: [[20, -30], [30, -30], [50, -30]],
        expect: { x: 50, y: -30, startX: 20, Gió: 10, Giỏ: 50, Chỗ: -10, Bước: 3, Hụt: 60, Giữ: 1, Khóa: 1, say: 'Hụt 60', other: -10 },
      },
    ],
    scripts: [
      [1, ['flag'], ['go', -40, 60]],
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Giữ', 0],
        ['set', 'Gió', 10],
        ['set', 'Chỗ', -40],
        ['set', 'Bước', 3],
        ['set', 'Hụt', 0],
        ['go', 20, -30],
        ['say', 'Đặt giỏ'],
        [
          'loop',
          [
            [
              'if',
              ['=', ['var', 'Khóa'], 0],
              [
                [
                  'either',
                  ['pressed'],
                  [['go', ['mx'], -30], ['set', 'Giữ', 1]],
                  [
                    [
                      'if',
                      ['=', ['var', 'Giữ'], 1],
                      [['set', 'Khóa', 1], ['set', 'Giỏ', ['pos']], ['send', 'Rơi']],
                    ],
                  ],
                ],
              ],
            ],
          ],
        ],
      ],
      [
        0,
        ['receive', 'Rơi'],
        ['set', 'i', 1],
        ['repeat', ['var', 'Bước'], [['add', 'Chỗ', ['var', 'Gió']], ['add', 'i', 1]]],
        ['set', 'Hụt', ['math', 'abs', ['-', ['var', 'Giỏ'], ['var', 'Chỗ']]]],
        ['send', 'Đến'],
        [
          'either',
          ['=', ['var', 'Hụt'], 0],
          [['say', 'Đỡ được']],
          [['send', 'Hụt']],
        ],
      ],
      [1, ['receive', 'Đến'], ['go', ['var', 'Chỗ'], 60]],
      [2, ['receive', 'Hụt'], ['say', ['join', 'Hụt ', ['var', 'Hụt']]]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Gió' && r[2] === 10),
      kind: 'variable',
      wrong: ['set', 'Gió', 20],
    }),
    expect: { x: -10, y: -30, startX: 20, Gió: 10, Giỏ: -10, Chỗ: -10, Bước: 3, Hụt: 0, Giữ: 1, Khóa: 1, say: 'Đỡ được', other: -10 },
    criteria: [
      'Mỗi bước quả trôi thêm một đoạn gió',
      'Giỏ đứng ở vị trí đã chọn',
      'Khoảng hụt là độ lệch giữa giỏ và quả',
      'Quả theo gió · gió thành 20',
      'Đổi gió từ 10 thành 20 để quả vượt giỏ đang thả ở -10.',
    ],
    hint: 'Gió mạnh hơn:Đổi gió từ 10 thành 20.',
  },
  {
    id: 'S337',
    pixar: [['tho', 'rua', 'dong-ho', '@dich'], 'duong-pho'],
    actors: ['Thỏ', 'Rùa', 'Đồng hồ', 'Vạch đích'],
    positions: [[-80, -50], [-140, 20], [150, 80], [150, 0]],
    sizes: [36, 36, 36, 28],
    layers: [4, 3, 2, 1],
    vars: ['Khóa', 'Làn', 'Chặn', 'Đổi', 'i', 'Kế', 'Ngang'],
    hiddenVars: ['Khóa', 'i', 'Kế'],
    lists: { Dãy: [] },
    guide: 'Bấm Đồng hồ, Rùa hoặc Vạch đích để xếp làn, rồi bấm Thỏ. Đồng hồ, Rùa, Vạch thì lần về làn cũ bị chặn và chỉ đổi được 2. Chỉ bấm Vạch thì đổi 1. Bấm Thỏ khi chưa chọn thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 1 }, { actor: 3 }, { actor: 0 }],
        expect: { Làn: 3, Chặn: 2, Đổi: 2, Kế: 3, Ngang: 0, Khóa: 1, x: 0, y: 50, startX: -80, otherY: 0, list: '2,1,3', say: 'Đổi 2' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 0 }],
        expect: { Làn: 3, Chặn: 1, Đổi: 1, Kế: 3, Ngang: -40, Khóa: 1, x: -40, y: 50, startX: -80, otherY: -50, list: '3', say: 'Đổi 1' },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Làn: 1, Chặn: 0, Đổi: 0, Kế: 0, Ngang: -80, Khóa: 0, x: -80, y: -50, startX: -80, otherY: 20, list: '', say: 'Chưa chọn' },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Làn', 1],
        ['set', 'Chặn', 0],
        ['set', 'Đổi', 0],
        ['set', 'Ngang', -80],
        ['set', 'Kế', 0],
        ['wipe', 'Dãy'],
        ['go', -80, -50],
        ['say', 'Đổi làn'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['length', 'Dãy'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Làn']]]],
        ],
      ],
      [
        0,
        ['receive', 'Làn'],
        ['set', 'i', 1],
        [
          'repeat',
          ['length', 'Dãy'],
          [
            ['set', 'Kế', ['item', ['var', 'i'], 'Dãy']],
            [
              'either',
              ['=', ['var', 'Kế'], ['var', 'Chặn']],
              [['say', 'Vướng']],
              [
                ['set', 'Chặn', ['var', 'Làn']],
                ['set', 'Làn', ['var', 'Kế']],
                ['add', 'Đổi', 1],
                ['add', 'Ngang', 40],
                ['go', ['var', 'Ngang'], ['-', ['×', ['-', ['var', 'Làn'], 1], 50], 50]],
              ],
            ],
            ['add', 'i', 1],
          ],
        ],
        ['send', 'Báo'],
      ],
      [
        1,
        ['receive', 'Báo'],
        ['go', -140, ['-', ['×', ['-', ['var', 'Chặn'], 1], 50], 50]],
      ],
      [2, ['receive', 'Báo'], ['say', ['join', 'Đổi ', ['var', 'Đổi']]]],
      [3, ['flag'], ['go', 150, 0]],
      [2, ['click'], ['push', 2, 'Dãy']],
      [1, ['click'], ['push', 1, 'Dãy']],
      [3, ['click'], ['push', 3, 'Dãy']],
      [1, ['flag'], ['go', -140, 20]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Chặn' && Array.isArray(r[2]) && r[2][1] === 'Làn'),
      kind: 'variable',
      wrong: ['set', 'Chặn', ['var', 'Kế']],
    }),
    expect: {
      Làn: 3,
      Chặn: 2,
      Đổi: 2,
      Kế: 3,
      Ngang: 0,
      Khóa: 1,
      x: 0,
      y: 50,
      startX: -80,
      otherY: 0,
      list: '2,1,3',
      say: 'Đổi 2',
    },
    criteria: [
      'Rùa chặn làn vừa rời',
      'Trở lại làn đang chặn thì không được tính',
      'Mỗi lần sang làn khác thì tiến thêm một đoạn',
      'Bạn chắn đường · chặn làn mới',
      'Đổi chỗ lưu làn cũ thành làn vừa tới để rùa chặn nhầm.',
    ],
    hint: 'Chặn nhầm làn:Đổi làn cũ đang lưu thành làn vừa tới.',
    printBreak: { 2: 2 },
    dense: true,
  },
  {
    id: 'S343',
    pixar: [['ech', 'ca', 'the-so', 'dong-ho', '@la'], 'ao-sen'],
    actors: ['Ếch', 'Cá', 'Thẻ số', 'Đồng hồ', 'Lá sen'],
    positions: [[-30, 20], [100, 30], [-150, 80], [140, 80], [20, -40]],
    sizes: [36, 36, 36, 36, 70],
    layers: [5, 4, 2, 3, 1],
    vars: ['Khóa', 'Đích', 'Thẻ', 'Khớp', 'i', 'Mã', 'U', 'V', 'W', 'Giờ', 'Số'],
    hiddenVars: ['Khóa', 'i', 'Mã', 'U', 'V', 'W'],
    lists: { Dãy: [], Lượt: [] },
    guide: 'Bấm Đồng hồ để nhớ lá 3, hoặc bấm Cá để nhớ lá 1, rồi bấm Ếch. Cả hai cách đều đảo về chỗ cũ, nhưng số nhớ khác nhau. Bấm Ếch khi chưa chọn thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 0 }],
        expect: { Đích: 3, Thẻ: 4, Khớp: 3, Giờ: 3, Số: 4, Khóa: 1, list: '4,1,7', say: 'Về chỗ', x: -30, startX: -30 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 1 }, { actor: 0 }],
        expect: { Đích: 1, Thẻ: 1, Khớp: 3, Giờ: 3, Số: 1, Khóa: 1, list: '4,1,7', say: 'Về chỗ', x: -30, startX: -30 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Đích: 0, Thẻ: 0, Khớp: 0, Giờ: 0, Số: 0, Khóa: 0, list: '4,1,7', say: 'Chưa chọn', x: -30, startX: -30 },
      },
    ],
    scripts: [
      [
        0,
        ['receive', 'Đảo'],
        ['set', 'i', 1],
        [
          'repeat',
          4,
          [
            ['set', 'Mã', ['item', ['var', 'i'], 'Lượt']],
            ['set', 'U', ['item', 1, 'Dãy']],
            ['set', 'V', ['item', 2, 'Dãy']],
            ['set', 'W', ['item', 3, 'Dãy']],
            ['wipe', 'Dãy'],
            [
              'either',
              ['=', ['var', 'Mã'], 1],
              [
                ['push', ['var', 'V'], 'Dãy'],
                ['push', ['var', 'U'], 'Dãy'],
                ['push', ['var', 'W'], 'Dãy'],
              ],
              [
                ['push', ['var', 'U'], 'Dãy'],
                ['push', ['var', 'W'], 'Dãy'],
                ['push', ['var', 'V'], 'Dãy'],
              ],
            ],
            ['if', ['=', ['var', 'i'], 2], [['set', 'Thẻ', ['item', ['var', 'Đích'], 'Dãy']]]],
            ['add', 'i', 1],
          ],
        ],
        ['if', ['=', ['item', 1, 'Dãy'], 4], [['add', 'Khớp', 1]]],
        ['if', ['=', ['item', 2, 'Dãy'], 1], [['add', 'Khớp', 1]]],
        ['if', ['=', ['item', 3, 'Dãy'], 7], [['add', 'Khớp', 1]]],
        [
          'either',
          ['=', ['var', 'Khớp'], 3],
          [['send', 'Về']],
          [['say', 'Lạc']],
        ],
      ],
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Đích', 0],
        ['set', 'Thẻ', 0],
        ['set', 'Khớp', 0],
        ['set', 'Giờ', 0],
        ['set', 'Số', 0],
        ['wipe', 'Dãy'],
        ['wipe', 'Lượt'],
        ['push', 4, 'Dãy'],
        ['push', 1, 'Dãy'],
        ['push', 7, 'Dãy'],
        ['push', 1, 'Lượt'],
        ['push', 2, 'Lượt'],
        ['push', 2, 'Lượt'],
        ['push', 1, 'Lượt'],
        ['say', 'Chọn lá'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['var', 'Đích'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Đảo']]]],
        ],
      ],
      [3, ['click'], ['set', 'Đích', 3]],
      [1, ['click'], ['set', 'Đích', 1]],
      [1, ['receive', 'Về'], ['say', 'Về chỗ']],
      [2, ['receive', 'Về'], ['set', 'Số', ['var', 'Thẻ']]],
      [3, ['receive', 'Về'], ['set', 'Giờ', ['var', 'Khớp']]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'push' && r[1] === 2 && r[2] === 'Lượt'),
      kind: 'variable',
      wrong: ['push', 1, 'Lượt'],
    }),
    expect: { Đích: 3, Thẻ: 4, Khớp: 3, Giờ: 3, Số: 4, Khóa: 1, list: '4,1,7', say: 'Về chỗ', x: -30, startX: -30 },
    criteria: [
      'Mỗi mã đổi chỗ hai lá',
      'Lá đích được nhớ trước khi đảo ngược',
      'Đảo đúng thứ tự thì ba lá về chỗ cũ',
      'Ao đổi chỗ · mã thứ hai',
      'Đổi mã thứ hai từ 2 thành 1 để lượt tiến bị lặp và không đảo về.',
    ],
    hint: 'Mã thứ hai:Đổi mã thứ hai từ 2 thành 1.',
  },
  {
    id: 'S361',
    pixar: [['tho', 'dong-ho', '@bac'], 'lop-hoc'],
    actors: ['Thỏ', 'Đồng hồ', 'Cầu thang'],
    positions: [[-60, -20], [120, 70], [80, -40]],
    sizes: [36, 36, 32],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Bậc'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Thỏ. Quỹ có bốn giây và mỗi bước tiêu một giây. Bậc cao nhất là số bước đi hết quỹ.',
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Bậc', 0], ['say', 'Bước đi']],
      [0, ['click'], ['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Bước']]]],
      [0, ['receive', 'Bước'], ['repeat', 4, [['add', 'Bậc', 1]]], ['say', 'Hết giờ']],
      [1, ['flag']],
    ],
    bug: (scripts) => {
      const path = findPath(scripts, (r) => r[0] === 'repeat' && r[1] === 4);
      const row = path.reduce((a, i) => a[i], scripts);
      return { path, kind: 'variable', wrong: ['repeat', 2, row[2]] };
    },
    expect: { Bậc: 4, Khóa: 1, say: 'Hết giờ', x: -60, startX: -60 },
    criteria: [
      'Mỗi bước tiêu một giây trong quỹ',
      'Bậc tăng đúng một lần mỗi bước',
      'Hết quỹ thì dừng ở bậc cao nhất',
      'Bước tính giờ · quỹ còn hai',
      'Đổi số bước từ 4 thành 2 để quỹ hết sớm.',
    ],
    hint: 'Quỹ còn hai:Đổi số bước từ 4 thành 2.',
  },
  {
    id: 'S371',
    pixar: [['ech', 'vien-ngoc', '@la'], 'ao-sen'],
    actors: ['Ếch', 'Ngọc', 'Lá sen'],
    positions: [[-20, 10], [90, 20], [-80, -40]],
    sizes: [36, 36, 70],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Yêu', 'Tầng', 'i'],
    hiddenVars: ['Khóa', 'i'],
    lists: { Dãy: [] },
    guide: 'Màu yêu cầu bắt đầu là 1. Bấm Ngọc khi đang cần 1, bấm Lá sen khi đang cần 2. Đủ bốn lần xen màu thì tầng 4. Hai lần thì tầng 2. Bấm Lá sen ngay từ đầu thì sai màu. Bấm Ếch khi chưa nhặt thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 1 }, { actor: 2 }, { actor: 1 }, { actor: 2 }],
        expect: { Yêu: 1, Tầng: 4, Khóa: 0, say: 'Tầng 4', x: -20, startX: -20 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 1 }, { actor: 2 }],
        expect: { Yêu: 1, Tầng: 2, Khóa: 0, say: 'Tầng 2', x: -20, startX: -20 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }],
        expect: { Yêu: 1, Tầng: 0, Khóa: 0, say: 'Sai màu', x: -20, startX: -20 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Yêu: 1, Tầng: 0, Khóa: 0, say: 'Chưa chọn', x: -20, startX: -20 },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Yêu', 1], ['set', 'Tầng', 0], ['say', 'Chọn màu']],
      [
        1,
        ['click'],
        [
          'either',
          ['=', ['var', 'Yêu'], 1],
          [
            ['add', 'Tầng', 1],
            ['set', 'Yêu', ['-', 3, ['var', 'Yêu']]],
            ['say', ['join', 'Tầng ', ['var', 'Tầng']]],
          ],
          [['say', 'Sai màu']],
        ],
      ],
      [
        2,
        ['click'],
        [
          'either',
          ['=', ['var', 'Yêu'], 2],
          [
            ['add', 'Tầng', 1],
            ['set', 'Yêu', ['-', 3, ['var', 'Yêu']]],
            ['say', ['join', 'Tầng ', ['var', 'Tầng']]],
          ],
          [['say', 'Sai màu']],
        ],
      ],
      [0, ['click'], ['if', ['=', ['var', 'Tầng'], 0], [['say', 'Chưa chọn']]]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Yêu' && Array.isArray(r[2])),
      kind: 'variable',
      wrong: ['set', 'Yêu', 1],
    }),
    expect: { Yêu: 1, Tầng: 4, Khóa: 0, say: 'Tầng 4', x: -20, startX: -20 },
    criteria: [
      'Chỉ nhặt đúng màu đang yêu cầu',
      'Màu yêu cầu đổi ngay sau lần nhặt đúng',
      'Tầng bằng số lần nhặt đúng',
      'Hai sắc ngọc · không đổi màu',
      'Đổi phép lật màu thành luôn đặt 1 để chuỗi xen không còn tác dụng.',
    ],
    hint: 'Không đổi màu:Đổi phép lật màu thành luôn đặt 1.',
  },
  {
    id: 'S379',
    pixar: [['gio-sao', '@nuoc', 'vien-ngoc'], 'khu-vuon'],
    actors: ['Giỏ sao', 'Giọt nước', 'Ngọc'],
    positions: [[-30, 20], [40, -80], [110, 40]],
    sizes: [36, 50, 36],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Giỏ', 'Nước', 'Vạch'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Ngọc để hứng, bấm Giọt nước nếu bỏ lỡ. Ba ngọc và một giọt thì qua màn. Hai ngọc thì thiếu. Bấm Giỏ sao khi chưa hứng thì được nhắc. Nước tới vạch thì ngập.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 2 }, { actor: 1 }, { actor: 0 }],
        expect: { Giỏ: 3, Nước: 1, Vạch: 2, Khóa: 1, say: 'Qua màn', x: -30, y: 20, startX: -30, otherY: -40 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 0 }],
        expect: { Giỏ: 2, Nước: 0, Vạch: 2, Khóa: 1, say: 'Thiếu', x: -30, y: 20, startX: -30, otherY: -80 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Giỏ: 0, Nước: 0, Vạch: 2, Khóa: 0, say: 'Chưa hứng', x: -30, y: 20, startX: -30, otherY: -80 },
      },
    ],
    scripts: [
      [1, ['flag'], ['go', 40, -80]],
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Giỏ', 0], ['set', 'Nước', 0], ['set', 'Vạch', 2], ['say', 'Hứng ngọc']],
      [2, ['click'], ['add', 'Giỏ', 1]],
      [1, ['click'], ['add', 'Nước', 1], ['go', 40, ['+', -80, ['×', ['var', 'Nước'], 40]]]],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['var', 'Giỏ'], 0],
          [['say', 'Chưa hứng']],
          [
            ['set', 'Khóa', 1],
            [
              'either',
              ['<', ['var', 'Giỏ'], 3],
              [['say', 'Thiếu']],
              [
                [
                  'either',
                  ['<', ['var', 'Nước'], ['var', 'Vạch']],
                  [['say', 'Qua màn']],
                  [['say', 'Ngập']],
                ],
              ],
            ],
          ],
        ],
      ],
      [2, ['flag']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Vạch' && r[2] === 2),
      kind: 'condition',
      wrong: ['set', 'Vạch', 1],
    }),
    expect: { Giỏ: 3, Nước: 1, Vạch: 2, Khóa: 1, say: 'Qua màn', x: -30, y: 20, startX: -30, otherY: -40 },
    criteria: [
      'Ngọc hứng được thì giỏ tăng',
      'Ngọc rơi thì nước hồ dâng',
      'Qua màn khi giỏ đủ trước vạch ngập',
      'Mưa ngọc · vạch ngập sớm',
      'Đổi vạch ngập từ 2 thành 1 để hồ bị tính là ngập.',
    ],
    hint: 'Vạch ngập sớm:Đổi vạch ngập từ 2 thành 1.',
  },
  {
    id: 'S387',
    pixar: [['ech', '@moc', 'vien-ngoc', 'the-so'], 'thanh-pho-dem'],
    actors: ['Ếch', 'Mốc vàng', 'Ngọc', 'Thẻ số'],
    positions: [[-40, 10], [-120, 40], [100, 20], [140, 80]],
    sizes: [36, 90, 36, 36],
    layers: [4, 1, 3, 2],
    vars: ['Khóa', 'Mở', 'Ngọc', 'Giờ', 'Điểm', 'i', 'Nhánh', 'Số'],
    hiddenVars: ['Khóa', 'i', 'Nhánh'],
    lists: { Dãy: [] },
    guide: 'Bấm Thẻ số để đi nhánh thời gian, bấm Ngọc để lấy ngọc và đóng cửa, rồi bấm Ếch. Một lần thẻ rồi ngọc thì điểm 4. Bốn lần thẻ thì điểm 12. Bấm Ếch khi chưa chọn thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 2 }, { actor: 3 }, { actor: 3 }, { actor: 0 }],
        expect: { Mở: 0, Ngọc: 1, Giờ: 1, Điểm: 4, Số: 4, Khóa: 1, list: '2,1,2,2', say: 'Điểm 4', x: -40, startX: -40, other: 40 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 3 }, { actor: 3 }, { actor: 3 }, { actor: 0 }],
        expect: { Mở: 1, Ngọc: 0, Giờ: 4, Điểm: 12, Số: 12, Khóa: 1, list: '2,2,2,2', say: 'Điểm 12', x: -40, startX: -40, other: -40 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Mở: 1, Ngọc: 0, Giờ: 0, Điểm: 0, Số: 0, Khóa: 0, list: '', say: 'Chưa chọn', x: -40, startX: -40, other: -120 },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Mở', 1],
        ['set', 'Ngọc', 0],
        ['set', 'Giờ', 0],
        ['set', 'Điểm', 0],
        ['set', 'Số', 0],
        ['wipe', 'Dãy'],
        ['say', 'Chọn nhánh'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['length', 'Dãy'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Hang']]]],
        ],
      ],
      [
        0,
        ['receive', 'Hang'],
        ['set', 'i', 1],
        [
          'repeat',
          ['length', 'Dãy'],
          [
            ['set', 'Nhánh', ['item', ['var', 'i'], 'Dãy']],
            [
              'either',
              ['=', ['var', 'Nhánh'], 1],
              [
                ['add', 'Ngọc', 1],
                ['set', 'Mở', 0],
              ],
              [['if', ['=', ['var', 'Mở'], 1], [['add', 'Giờ', 1]]]],
            ],
            ['add', 'i', 1],
          ],
        ],
        ['set', 'Điểm', ['+', ['×', ['var', 'Giờ'], 3], ['var', 'Ngọc']]],
        ['send', 'Chốt'],
      ],
      [1, ['receive', 'Chốt'], ['go', ['-', 40, ['×', ['var', 'Mở'], 80]], 40]],
      [2, ['flag']],
      [3, ['receive', 'Chốt'], ['set', 'Số', ['var', 'Điểm']], ['say', ['join', 'Điểm ', ['var', 'Điểm']]]],
      [3, ['click'], ['push', 2, 'Dãy']],
      [2, ['click'], ['push', 1, 'Dãy']],
      [1, ['flag'], ['go', -120, 40]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Mở' && r[2] === 0),
      kind: 'variable',
      wrong: ['set', 'Mở', 1],
    }),
    expect: { Mở: 0, Ngọc: 1, Giờ: 1, Điểm: 4, Số: 4, Khóa: 1, list: '2,1,2,2', say: 'Điểm 4', x: -40, startX: -40, other: 40 },
    criteria: [
      'Nhánh ngọc đóng cửa lấy thời gian',
      'Nhánh thời gian chỉ tính khi cửa còn mở',
      'Điểm bằng ba lần số giây dư cộng số ngọc',
      'Hang hai nhánh · cửa không đóng',
      'Đổi đặt Mở thành 0 sang thành 1 để cửa thời gian không đóng.',
    ],
    hint: 'Cửa không đóng:Đổi đặt Mở thành 0 sang thành 1.',
  },
  {
    id: 'S393',
    pixar: [['ban-nho', 'o-khoa', 'the-so', 'dong-ho', '@bac'], 'bang-lop-hoc'],
    actors: ['Bạn nhỏ', 'Ổ khóa', 'Thẻ số', 'Đồng hồ', 'Cầu thang'],
    positions: [[-40, -20], [-130, 30], [150, 70], [-150, 80], [120, -50]],
    sizes: [36, 36, 36, 36, 32],
    layers: [5, 4, 2, 3, 1],
    vars: ['Khóa', 'Tầng', 'Mốc', 'Cứu2', 'Cứu4', 'i', 'Kế', 'Số', 'Giờ'],
    hiddenVars: ['Khóa', 'i', 'Kế'],
    lists: { Lượt: [], Dãy: [] },
    guide: 'Bấm Thẻ số khi làm đúng, bấm Cầu thang khi làm sai, rồi bấm Bạn nhỏ. Đúng đúng sai đúng đúng sai đúng thì về tầng 5 và mỗi mốc cứu một lần. Năm lần đúng thì không dùng mốc cứu. Bấm Bạn nhỏ khi chưa chọn thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 4 }, { actor: 2 }, { actor: 2 }, { actor: 4 }, { actor: 2 }, { actor: 0 }],
        expect: {
          Tầng: 5, Mốc: 4, Cứu2: 1, Cứu4: 1, Số: 2, Giờ: 5, Khóa: 1, wear: 2, x: 80, y: -20, startX: -40, list: '1,2,2,3,4,4,5', say: 'Tầng 5',
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 2 }, { actor: 2 }, { actor: 2 }, { actor: 0 }],
        expect: {
          Tầng: 5, Mốc: 4, Cứu2: 0, Cứu4: 0, Số: 0, Giờ: 5, Khóa: 1, wear: 2, x: 80, y: -20, startX: -40, list: '1,2,3,4,5', say: 'Tầng 5',
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: {
          Tầng: 0, Mốc: 0, Cứu2: 0, Cứu4: 0, Số: 0, Giờ: 0, Khóa: 0, wear: 1, x: -40, y: -20, startX: -40, list: '', say: 'Chưa chọn',
        },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Tầng', 0],
        ['set', 'Mốc', 0],
        ['set', 'Cứu2', 0],
        ['set', 'Cứu4', 0],
        ['set', 'Giờ', 0],
        ['set', 'Số', 0],
        ['wipe', 'Lượt'],
        ['wipe', 'Dãy'],
        ['wear', 'Một'],
        ['go', -40, -20],
        ['say', 'Chọn tầng'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['length', 'Lượt'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Leo']]]],
        ],
      ],
      [
        0,
        ['receive', 'Leo'],
        ['set', 'i', 1],
        [
          'repeat',
          ['length', 'Lượt'],
          [
            ['set', 'Kế', ['item', ['var', 'i'], 'Lượt']],
            ['send', 'Bước'],
            ['go', ['-', ['×', ['var', 'Tầng'], 24], 40], -20],
            ['push', ['var', 'Tầng'], 'Dãy'],
            ['add', 'i', 1],
          ],
        ],
        ['if', ['>', ['var', 'Tầng'], 4], [['wear', 'Hai']]],
        ['send', 'Ghi'],
      ],
      [
        0,
        ['receive', 'Bước'],
        [
          'either',
          ['=', ['var', 'Kế'], 1],
          [
            ['add', 'Tầng', 1],
            ['if', ['=', ['var', 'Tầng'], 2], [['set', 'Mốc', 2]]],
            ['if', ['=', ['var', 'Tầng'], 4], [['set', 'Mốc', 4]]],
          ],
          [
            ['if', ['=', ['var', 'Mốc'], 2], [['add', 'Cứu2', 1]]],
            ['if', ['=', ['var', 'Mốc'], 4], [['add', 'Cứu4', 1]]],
            ['set', 'Tầng', ['var', 'Mốc']],
          ],
        ],
      ],
      [2, ['receive', 'Ghi'], ['set', 'Số', ['+', ['var', 'Cứu2'], ['var', 'Cứu4']]]],
      [3, ['receive', 'Ghi'], ['set', 'Giờ', ['var', 'Tầng']], ['say', ['join', 'Tầng ', ['var', 'Tầng']]]],
      [4, ['flag'], ['go', 120, -50]],
      [2, ['click'], ['push', 1, 'Lượt']],
      [4, ['click'], ['push', 0, 'Lượt']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Tầng' && Array.isArray(r[2]) && r[2][1] === 'Mốc'),
      kind: 'condition',
      wrong: ['set', 'Tầng', 0],
    }),
    expect: {
      Tầng: 5,
      Mốc: 4,
      Cứu2: 1,
      Cứu4: 1,
      Số: 2,
      Giờ: 5,
      Khóa: 1,
      wear: 2,
      x: 80,
      y: -20,
      startX: -40,
      list: '1,2,2,3,4,4,5',
      say: 'Tầng 5',
    },
    criteria: [
      'Đúng thì lên một tầng và gặp mốc thì lưu mốc',
      'Sai thì về mốc gần nhất chứ không về đầu',
      'Mỗi mốc đếm số lần được dùng để cứu',
      'Tháp thử thách · về đầu hang',
      'Đổi chỗ đặt tầng theo mốc thành đặt 0 để mọi lần sai đều về đầu.',
    ],
    hint: 'Về đầu hang:Đổi đặt tầng theo mốc thành đặt 0.',
  },
  {
    id: 'S411',
    pixar: [['mat-troi', 'mam-cay', '@moc'], 'khu-vuon'],
    actors: ['Mặt Trời', 'Mầm cây', 'Mốc vàng'],
    positions: [[-40, -50], [60, -10], [0, 0]],
    sizes: [36, 36, 70],
    layers: [3, 2, 1],
    vars: [],
    hiddenVars: [],
    dragActor: 0,
    guide: 'Giữ mặt trời kéo dọc. Thả ở y 40, trên chân trời, thì mặt trời nói ngày. Thả ở y -20 thì còn đêm. Mức 1 hết khối nên mầm không nói hộ và không đổi trang phục.',
    gestures: [
      {
        kind: 'drag',
        path: [[-40, -50], [-40, 10], [-40, 40]],
        expect: { x: -40, y: 40, startX: -40, wear: 1, say: 'Ngày' },
      },
      {
        kind: 'drag',
        path: [[-40, -50], [-40, -30], [-40, -20]],
        expect: { x: -40, y: -20, startX: -40, wear: 1, say: 'Còn đêm' },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['go', -40, -50],
        [
          'loop',
          [
            [
              'either',
              ['pressed'],
              [['go', -40, ['my']]],
              [['either', ['>', ['height'], 0], [['say', 'Ngày']], [['say', 'Còn đêm']]]],
            ],
          ],
        ],
      ],
      [1, ['flag']],
      [2, ['flag']],
      [0, ['flag']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === '>' && r[1][0] === 'height'),
      kind: 'condition',
      wrong: ['<', ['height'], 0],
    }),
    expect: { x: -40, y: 40, startX: -40, say: 'Ngày', wear: 1 },
    criteria: [
      'Mặt trời chỉ được tính khi vượt mốc',
      'Mặt trời nói ngày sau khi vượt mốc',
      'Dưới mốc thì trời vẫn là đêm',
      'Nắng đầu ngày · dưới mốc',
      'Đổi vượt mốc thành còn dưới mốc để trời không sang ngày.',
    ],
    hint: 'Dưới mốc:Đổi vượt chân trời thành còn ở dưới.',
  },
  {
    id: 'S418',
    pixar: [['ban-nho', 'ban-dong-hanh', '@hop'], 'lop-hoc'],
    actors: ['Bạn nhỏ', 'Bạn đồng hành', 'Hòm'],
    positions: [[-50, 10], [50, 10], [0, -40]],
    sizes: [36, 36, 55],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Đã1', 'Đã2', 'Số'],
    hiddenVars: ['Khóa'],
    lists: { Dãy: [] },
    guide: 'Bấm Bạn nhỏ và Bạn đồng hành, mỗi người một lá. Bấm lại người đã bỏ thì lá không vào hòm. Rồi bấm Hòm. Đủ hai lá thì niêm. Một lá thì thừa. Chưa bấm ai thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 0 }, { actor: 0 }, { actor: 1 }, { actor: 2 }],
        expect: { Khóa: 0, Đã1: 1, Đã2: 1, Số: 2, list: '1,2', say: 'Niêm', x: -50, startX: -50 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 1 }, { actor: 2 }],
        expect: { Khóa: 0, Đã1: 0, Đã2: 1, Số: 1, list: '2', say: 'Thừa', x: -50, startX: -50 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }],
        expect: { Khóa: 0, Đã1: 0, Đã2: 0, Số: 0, list: '', say: 'Chưa đủ', x: -50, startX: -50 },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Đã1', 0], ['set', 'Đã2', 0], ['set', 'Số', 0], ['wipe', 'Dãy'], ['say', 'Bỏ phiếu']],
      [0, ['click'], ['if', ['=', ['var', 'Đã1'], 0], [['set', 'Đã1', 1], ['push', 1, 'Dãy']]]],
      [1, ['click'], ['if', ['=', ['var', 'Đã2'], 0], [['set', 'Đã2', 1], ['push', 2, 'Dãy']]]],
      [
        2,
        ['click'],
        [
          'either',
          ['=', ['length', 'Dãy'], 0],
          [['say', 'Chưa đủ']],
          [
            ['set', 'Số', ['length', 'Dãy']],
            ['either', ['=', ['var', 'Số'], 2], [['wear', 'Hai'], ['say', 'Niêm']], [['say', 'Thừa']]],
          ],
        ],
      ],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Đã1' && r[2] === 1),
      kind: 'variable',
      wrong: ['set', 'Đã1', 0],
    }),
    expect: { Khóa: 0, Đã1: 1, Đã2: 1, Số: 2, list: '1,2', say: 'Niêm', x: -50, startX: -50 },
    criteria: [
      'Mỗi người có đúng một lá trong hòm',
      'Lá bỏ thêm của cùng một người không vào hòm',
      'Hòm niêm khi đủ hai lá hợp lệ',
      'Một lá phiếu · lá thứ hai',
      'Đổi dấu đã bỏ phiếu thành chưa bỏ để cùng một người bỏ hai lá.',
    ],
    hint: 'Lá thứ hai:Đổi dấu đã bỏ thành chưa bỏ.',
  },
  {
    id: 'S425',
    pixar: [['ban-nho', 'ro-bot-nho', '@binh'], 'khu-vuon'],
    actors: ['Bạn nhỏ', 'Rô-bốt', 'Bình'],
    positions: [[-40, 0], [90, 20], [10, -30]],
    sizes: [36, 36, 50],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Hạn', 'Lần', 'Tránh', 'Mới', 'i'],
    hiddenVars: ['Khóa', 'i'],
    guide: 'Bấm Bình mỗi lần dùng chai. Còn trong hạn 3 thì cộng số chai đã tránh. Lần thứ tư đổi chai mới và đếm lại từ một. Hai lần thì tránh 2. Bấm Bạn nhỏ khi chưa dùng thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 2 }, { actor: 2 }],
        expect: { Khóa: 0, Hạn: 3, Lần: 1, Tránh: 3, Mới: 1, say: 'Tránh 3', x: -40, startX: -40 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }],
        expect: { Khóa: 0, Hạn: 3, Lần: 2, Tránh: 2, Mới: 0, say: 'Tránh 2', x: -40, startX: -40 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Khóa: 0, Hạn: 3, Lần: 0, Tránh: 0, Mới: 0, say: 'Chưa chọn', x: -40, startX: -40 },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Hạn', 3],
        ['set', 'Lần', 0],
        ['set', 'Tránh', 0],
        ['set', 'Mới', 0],
        ['say', 'Chọn chai'],
      ],
      [
        2,
        ['click'],
        ['add', 'Lần', 1],
        [
          'either',
          ['>', ['var', 'Lần'], ['var', 'Hạn']],
          [['set', 'Lần', 1], ['add', 'Mới', 1], ['send', 'Đổi']],
          [['add', 'Tránh', 1]],
        ],
        ['say', ['join', 'Tránh ', ['var', 'Tránh']]],
      ],
      [
        0,
        ['click'],
        ['either', ['=', ['var', 'Tránh'], 0], [['say', 'Chưa chọn']], [['say', ['join', 'Tránh ', ['var', 'Tránh']]]]],
      ],
      [1, ['flag']],
      [2, ['flag'], ['wear', 'Một']],
      [2, ['receive', 'Đổi'], ['wear', 'Hai']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Hạn'),
      kind: 'variable',
      wrong: ['set', 'Hạn', 1],
    }),
    expect: { Khóa: 0, Hạn: 3, Lần: 1, Tránh: 3, Mới: 1, say: 'Tránh 3', x: -40, startX: -40 },
    criteria: [
      'Mỗi lần dùng tăng số lần của chai hiện tại',
      'Trong hạn thì cộng một chai đã tránh mua thêm',
      'Quá hạn thì đổi chai mới và đếm lại từ một',
      'Nhựa dùng lại · hạn còn một',
      'Đổi hạn dùng lại từ 3 thành 1 để phải đổi chai sớm.',
    ],
    hint: 'Hạn còn một:Đổi hạn dùng lại từ 3 thành 1.',
  },
  {
    id: 'S433',
    pixar: [['ban-nho', 'ro-bot-nho', '@giay', '@binh', '@qua'], 'lop-hoc'],
    actors: ['Bạn nhỏ', 'Rô-bốt', 'Giấy', 'Bình', 'Quả'],
    positions: [[-30, -20], [110, 40], [-120, 20], [0, 30], [120, -40]],
    sizes: [36, 36, 40, 45, 40],
    layers: [5, 4, 2, 3, 1],
    vars: ['Khóa', 'Giấy', 'Bình', 'Quả', 'i', 'Vỏ', 'Ruột', 'Số'],
    hiddenVars: ['Khóa', 'i', 'Vỏ', 'Ruột'],
    lists: { Dãy: [] },
    guide: 'Bấm Giấy, Quả hoặc Bình để xếp từng phần. Giấy rồi quả, bình rồi quả, giấy rồi bình thì mỗi thùng được 2. Chỉ giấy rồi quả thì giấy 1 và quả 1. Bấm Bạn nhỏ khi chưa chọn thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 4 }, { actor: 3 }, { actor: 4 }, { actor: 2 }, { actor: 3 }, { actor: 0 }],
        expect: { Khóa: 1, Giấy: 2, Bình: 2, Quả: 2, Số: 6, list: '1,3,2,3,1,2', say: 'Giấy 2', x: -30, startX: -30 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 4 }, { actor: 0 }],
        expect: { Khóa: 1, Giấy: 1, Bình: 0, Quả: 1, Số: 2, list: '1,3', say: 'Giấy 1', x: -30, startX: -30 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Khóa: 0, Giấy: 0, Bình: 0, Quả: 0, Số: 0, list: '', say: 'Chưa chọn', x: -30, startX: -30 },
      },
    ],
    scripts: [
      [
        0,
        ['receive', 'Thùng'],
        ['set', 'i', 1],
        [
          'repeat',
          3,
          [
            [
              'either',
              ['>', ['var', 'i'], ['length', 'Dãy']],
              [['add', 'i', 0]],
              [
                ['set', 'Vỏ', ['item', ['var', 'i'], 'Dãy']],
                ['add', 'i', 1],
                ['set', 'Ruột', ['item', ['var', 'i'], 'Dãy']],
                ['add', 'i', 1],
                ['either', ['=', ['var', 'Vỏ'], 1], [['add', 'Giấy', 1]], [['add', 'Bình', 1]]],
                [
                  'either',
                  ['=', ['var', 'Ruột'], 3],
                  [['add', 'Quả', 1]],
                  [['either', ['=', ['var', 'Ruột'], 1], [['add', 'Giấy', 1]], [['add', 'Bình', 1]]]],
                ],
              ],
            ],
          ],
        ],
        ['set', 'Số', ['+', ['+', ['var', 'Giấy'], ['var', 'Bình']], ['var', 'Quả']]],
        ['send', 'Hiện'],
        ['say', ['join', 'Giấy ', ['var', 'Giấy']]],
      ],
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Giấy', 0],
        ['set', 'Bình', 0],
        ['set', 'Quả', 0],
        ['set', 'Số', 0],
        ['wipe', 'Dãy'],
        ['say', 'Chọn thùng'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['length', 'Dãy'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Thùng']]]],
        ],
      ],
      [2, ['click'], ['push', 1, 'Dãy']],
      [3, ['click'], ['push', 2, 'Dãy']],
      [4, ['click'], ['push', 3, 'Dãy']],
      [1, ['receive', 'Hiện'], ['set', 'Số', ['var', 'Số']]],
      [2, ['flag'], ['go', -120, 20]],
      [3, ['flag'], ['go', 0, 30]],
      [4, ['flag'], ['go', 120, -40]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Ruột'),
      kind: 'variable',
      wrong: ['set', 'Ruột', ['var', 'Vỏ']],
    }),
    expect: { Khóa: 1, Giấy: 2, Bình: 2, Quả: 2, Số: 6, list: '1,3,2,3,1,2', say: 'Giấy 2', x: -30, startX: -30 },
    criteria: [
      'Mỗi món được tách thành vỏ và ruột',
      'Vỏ giấy và vỏ bình vào hai thùng khác nhau',
      'Ruột vào thùng của đúng loại',
      'Thùng ba màu · ruột thành vỏ',
      'Đổi phần ruột thành chính phần vỏ để ruột không vào thùng riêng.',
    ],
    hint: 'Ruột thành vỏ:Đổi phần ruột thành chính phần vỏ.',
    dense: true,
  },
  {
    id: 'S443',
    pixar: [['mam-cay', 'mat-troi', 'dong-ho', '@nuoc', '@hoa'], 'khu-vuon'],
    actors: ['Mầm cây', 'Mặt Trời', 'Đồng hồ', 'Giọt nước', 'Hoa'],
    positions: [[-20, -30], [100, 50], [-140, 70], [40, 20], [80, -40]],
    sizes: [36, 36, 36, 40, 40],
    layers: [5, 3, 4, 2, 1],
    vars: ['Khóa', 'Nước', 'Lớn', 'Thiếu', 'Nắng', 'i', 'Mưa', 'Giờ', 'Số'],
    hiddenVars: ['Khóa', 'i', 'Mưa'],
    lists: { Dãy: [], Mưa: [] },
    guide: 'Bấm Giọt nước cho ngày mưa, bấm Mặt Trời cho ngày nắng, rồi bấm Mầm cây. Mưa nắng mưa nắng nắng mưa nắng thì cây lớn 6 và thiếu 1. Ba ngày mưa thì không thiếu. Bấm Mầm cây khi chưa lập thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 1 }, { actor: 3 }, { actor: 1 }, { actor: 1 }, { actor: 3 }, { actor: 1 }, { actor: 0 }],
        expect: {
          Khóa: 1, Nước: 0, Lớn: 6, Thiếu: 1, Nắng: 4, Giờ: 1, Số: 4, other: 80, wear: 2, list: '1,0,1,0,0,1,0', say: 'Lớn 6', x: -20, startX: -20,
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 3 }, { actor: 3 }, { actor: 0 }],
        expect: {
          Khóa: 1, Nước: 3, Lớn: 3, Thiếu: 0, Nắng: 0, Giờ: 0, Số: 0, other: 100, wear: 1, list: '1,2,3', say: 'Lớn 3', x: -20, startX: -20,
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: {
          Khóa: 0, Nước: 0, Lớn: 0, Thiếu: 0, Nắng: 0, Giờ: 0, Số: 0, other: 100, wear: 1, list: '', say: 'Chưa lập', x: -20, startX: -20,
        },
      },
    ],
    scripts: [
      [
        0,
        ['receive', 'Ngày'],
        ['set', 'i', 1],
        [
          'repeat',
          ['length', 'Mưa'],
          [
            ['set', 'Mưa', ['item', ['var', 'i'], 'Mưa']],
            ['either', ['=', ['var', 'Mưa'], 1], [['add', 'Nước', 2]], [['add', 'Nắng', 1]]],
            [
              'either',
              ['>', ['var', 'Nước'], 0],
              [['add', 'Nước', -1], ['add', 'Lớn', 1], ['push', ['var', 'Nước'], 'Dãy']],
              [['add', 'Thiếu', 1], ['push', 0, 'Dãy']],
            ],
            ['add', 'i', 1],
          ],
        ],
        ['if', ['>', ['var', 'Lớn'], 4], [['wear', 'Hai']]],
        ['if', ['>', ['var', 'Nắng'], 0], [['set', 'Số', ['var', 'Nắng']]]],
        ['send', 'Chốt'],
        ['say', ['join', 'Lớn ', ['var', 'Lớn']]],
      ],
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Nước', 0],
        ['set', 'Lớn', 0],
        ['set', 'Thiếu', 0],
        ['set', 'Nắng', 0],
        ['set', 'Giờ', 0],
        ['set', 'Số', 0],
        ['wipe', 'Dãy'],
        ['wipe', 'Mưa'],
        ['wear', 'Một'],
        ['go', -20, -30],
        ['say', 'Lập lịch'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['length', 'Mưa'], 0],
          [['say', 'Chưa lập']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Ngày']]]],
        ],
      ],
      [3, ['click'], ['push', 1, 'Mưa']],
      [1, ['click'], ['push', 0, 'Mưa']],
      [1, ['flag'], ['go', 100, 50]],
      [1, ['receive', 'Chốt'], ['go', ['-', 100, ['×', ['var', 'Thiếu'], 20]], 50]],
      [2, ['receive', 'Chốt'], ['set', 'Giờ', ['var', 'Thiếu']]],
      [4, ['flag'], ['go', 80, -40]],
      [4, ['receive', 'Chốt'], ['go', 80, ['-', ['×', ['var', 'Lớn'], 6], 20]]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'add' && r[1] === 'Nước' && r[2] === 2),
      kind: 'variable',
      wrong: ['add', 'Nước', 1],
    }),
    expect: {
      Khóa: 1,
      Nước: 0,
      Lớn: 6,
      Thiếu: 1,
      Nắng: 4,
      Giờ: 1,
      Số: 4,
      other: 80,
      wear: 2,
      list: '1,0,1,0,0,1,0',
      say: 'Lớn 6',
      x: -20,
      startX: -20,
    },
    criteria: [
      'Ngày mưa cộng nước và ngày nắng không cộng',
      'Nước dư được giữ sang ngày hôm sau',
      'Ngày không còn nước thì tính là thiếu',
      'Vườn một tháng · mưa chỉ một giọt',
      'Đổi mưa từ hai giọt thành một giọt để không còn nước dư.',
    ],
    hint: 'Mưa chỉ một giọt:Đổi mưa từ hai giọt thành một.',
  },
  {
    id: 'S461',
    pixar: [['ban-nho', 'o-khoa', '@ve-a'], 'nha-ga'],
    actors: ['Bạn nhỏ', 'Ổ khóa', 'Vé A'],
    positions: [[-40, 0], [70, 20], [-120, 30]],
    sizes: [36, 36, 40],
    layers: [3, 2, 1],
    vars: ['In', 'Hôm'],
    hiddenVars: [],
    guide: 'Bấm Vé A để đặt vé trước cổng. Ngày in trùng ngày tham quan thì khóa báo hợp lệ. Bấm Bạn nhỏ khi chưa đặt thì được nhắc. Mức 1 hết khối nên vé không kéo tự do và khóa không trượt.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }],
        expect: { In: 5, Hôm: 5, say: 'Hợp lệ', x: -40, startX: -40, other: 70 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { In: 5, Hôm: 5, say: 'Chưa đặt', x: -40, startX: -40, other: 70 },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'In', 5], ['set', 'Hôm', 5], ['say', 'Đặt vé']],
      [2, ['click'], ['send', 'So']],
      [0, ['click'], ['say', 'Chưa đặt']],
      [
        0,
        ['receive', 'So'],
        ['either', ['=', ['var', 'In'], ['var', 'Hôm']], [['send', 'Mở']], [['say', 'Vào ngày 5']]],
      ],
      [1, ['receive', 'Mở'], ['say', 'Hợp lệ']],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Hôm'),
      kind: 'variable',
      wrong: ['set', 'Hôm', 6],
    }),
    expect: { In: 5, Hôm: 5, say: 'Hợp lệ', x: -40, startX: -40, other: 70 },
    criteria: [
      'Ngày in được so với ngày tham quan',
      'Trùng ngày thì khóa báo hợp lệ',
      'Lệch ngày thì vé nhắc ngày được vào',
      'Vé vào cổng · lệch một ngày',
      'Đổi ngày tham quan từ 5 thành 6 để vé không trùng.',
    ],
    hint: 'Lệch một ngày:Đổi ngày tham quan từ 5 thành 6.',
  },
  {
    id: 'S471',
    pixar: [['cu', 'ban-nho', '@sach'], 'thu-vien'],
    actors: ['Cú', 'Bạn nhỏ', 'Sách'],
    positions: [[-50, 10], [60, 20], [0, -40]],
    sizes: [36, 36, 45],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Kệ', 'Mượn', 'Ngưỡng'],
    hiddenVars: ['Khóa'],
    guide: 'Bấm Sách để mượn, bấm Bạn nhỏ để trả, rồi bấm Cú. Mượn một lần rồi trả thì kệ vẫn 3. Mượn hai lần rồi trả một thì kệ còn 2. Trả khi chưa mượn thì được nhắc thừa.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 1 }, { actor: 0 }],
        expect: { Khóa: 0, Kệ: 3, Mượn: 0, Ngưỡng: 0, say: 'Kệ 3', x: -50, startX: -50 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 2 }, { actor: 2 }, { actor: 1 }, { actor: 0 }],
        expect: { Khóa: 0, Kệ: 2, Mượn: 1, Ngưỡng: 0, say: 'Kệ 2', x: -50, startX: -50 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 1 }],
        expect: { Khóa: 0, Kệ: 3, Mượn: 0, Ngưỡng: 0, say: 'Thừa', x: -50, startX: -50 },
      },
    ],
    scripts: [
      [0, ['flag'], ['set', 'Khóa', 0], ['set', 'Kệ', 3], ['set', 'Mượn', 0], ['set', 'Ngưỡng', 0], ['say', 'Nhập kho']],
      [2, ['click'], ['if', ['>', ['var', 'Kệ'], 0], [['add', 'Kệ', -1], ['add', 'Mượn', 1]]]],
      [
        1,
        ['click'],
        [
          'either',
          ['>', ['var', 'Mượn'], ['var', 'Ngưỡng']],
          [['add', 'Mượn', -1], ['add', 'Kệ', 1]],
          [['say', 'Thừa']],
        ],
      ],
      [0, ['click'], ['say', ['join', 'Kệ ', ['var', 'Kệ']]]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Ngưỡng'),
      kind: 'variable',
      wrong: ['set', 'Ngưỡng', 9],
    }),
    expect: { Khóa: 0, Kệ: 3, Mượn: 0, Ngưỡng: 0, say: 'Kệ 3', x: -50, startX: -50 },
    criteria: [
      'Mượn làm giảm sách trên kệ',
      'Trả chỉ chạy khi đang có sách mượn',
      'Trả thừa không làm tăng kệ',
      'Số sách còn · ngưỡng quá cao',
      'Đổi ngưỡng trả từ 0 thành 9 để lần trả đúng không chạy.',
    ],
    hint: 'Ngưỡng quá cao:Đổi ngưỡng trả từ 0 thành 9.',
  },
  {
    id: 'S481',
    pixar: [['ban-nho', 'dong-ho', '@sach'], 'lop-hoc'],
    actors: ['Bạn nhỏ', 'Đồng hồ', 'Sách'],
    positions: [[-40, 0], [100, 50], [20, -40]],
    sizes: [36, 36, 45],
    layers: [3, 2, 1],
    vars: ['Khóa', 'Cần', 'Dài', 'Giờ', 'i', 'Ô'],
    hiddenVars: ['Khóa', 'i', 'Ô'],
    lists: { Dãy: [], Bạn: [] },
    guide: 'Bấm Đồng hồ cho giờ rảnh, bấm Sách cho giờ bận, rồi bấm Bạn nhỏ. Rảnh, bận, rảnh, rảnh thì gặp ở giờ 3. Bốn giờ rảnh thì gặp ở giờ 1. Chưa tô thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 1 }, { actor: 2 }, { actor: 1 }, { actor: 1 }, { actor: 0 }],
        expect: { Khóa: 0, Cần: 2, Dài: 2, Giờ: 3, list: '1,0,1,1', say: 'Giờ 3', x: -40, startX: -40 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 1 }, { actor: 0 }],
        expect: { Khóa: 0, Cần: 2, Dài: 4, Giờ: 1, list: '1,1,1,1', say: 'Giờ 1', x: -40, startX: -40 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Khóa: 0, Cần: 2, Dài: 0, Giờ: 0, list: '', say: 'Chưa tô', x: -40, startX: -40 },
      },
    ],
    scripts: [
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Cần', 2],
        ['set', 'Dài', 0],
        ['set', 'Giờ', 0],
        ['wipe', 'Dãy'],
        ['wipe', 'Bạn'],
        ['say', 'Tô lịch'],
      ],
      [1, ['click'], ['push', 1, 'Dãy'], ['push', 1, 'Bạn']],
      [2, ['click'], ['push', 0, 'Dãy'], ['push', 0, 'Bạn']],
      [
        0,
        ['click'],
        ['either', ['=', ['length', 'Dãy'], 0], [['say', 'Chưa tô']], [['send', 'Giao']]],
      ],
      [
        0,
        ['receive', 'Giao'],
        ['set', 'Dài', 0],
        ['set', 'Giờ', 0],
        ['set', 'i', 1],
        [
          'repeat',
          ['length', 'Dãy'],
          [
            ['set', 'Ô', ['+', ['item', ['var', 'i'], 'Dãy'], ['item', ['var', 'i'], 'Bạn']]],
            [
              'either',
              ['=', ['var', 'Ô'], 2],
              [
                ['add', 'Dài', 1],
                ['if', ['=', ['var', 'Dài'], ['var', 'Cần']], [['set', 'Giờ', ['+', ['-', ['var', 'i'], ['var', 'Cần']], 1]]]],
              ],
              [['set', 'Dài', 0]],
            ],
            ['add', 'i', 1],
          ],
        ],
        ['either', ['>', ['var', 'Giờ'], 0], [['say', ['join', 'Giờ ', ['var', 'Giờ']]]], [['say', 'Không gặp']]],
      ],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Cần'),
      kind: 'variable',
      wrong: ['set', 'Cần', 3],
    }),
    expect: { Khóa: 0, Cần: 2, Dài: 2, Giờ: 3, list: '1,0,1,1', say: 'Giờ 3', x: -40, startX: -40 },
    criteria: [
      'Ô chung phải rảnh trên cả hai lịch',
      'Các ô chung phải đứng liền nhau',
      'Báo giờ bắt đầu của đoạn đủ dài sớm nhất',
      'Giao hai lịch · cần ba ô',
      'Đổi độ dài cần từ 2 thành 3 để không còn đoạn nào đủ.',
    ],
    hint: 'Cần ba ô:Đổi độ dài cần từ 2 thành 3.',
  },
  {
    id: 'S490',
    pixar: [['xe-nho', 'ro-bot-nho', '@truong', '@moc'], 'duong-pho'],
    actors: ['Xe nhỏ', 'Rô-bốt', 'Trường học', 'Mốc vàng'],
    positions: [[-80, -20], [40, 40], [140, -50], [20, 20]],
    sizes: [36, 36, 40, 70],
    layers: [4, 3, 1, 2],
    vars: ['Khóa', 'Còn', 'Đi', 'Cô', 'i', 'Ô', 'Trước'],
    hiddenVars: ['Khóa', 'i', 'Ô'],
    lists: { Dãy: [], Lối: [] },
    guide: 'Bấm Mốc vàng cho ô mở, bấm Rô-bốt cho ô chặn, rồi bấm Xe nhỏ. Hai ô mở rồi một ô chặn thì xe về 2. Bốn ô mở thì xe về 4. Chưa đặt thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 3 }, { actor: 1 }, { actor: 3 }, { actor: 3 }, { actor: 0 }],
        expect: { Khóa: 1, Còn: 0, Đi: 2, Cô: 3, Trước: 2, list: '0,1', say: 'Về 2', x: 0, startX: -80 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 3 }, { actor: 3 }, { actor: 3 }, { actor: 3 }, { actor: 0 }],
        expect: { Khóa: 1, Còn: 1, Đi: 4, Cô: 0, Trước: 4, list: '0,1,2,3', say: 'Về 4', x: 80, startX: -80 },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: { Khóa: 0, Đi: 0, Cô: 0, Trước: 0, list: '', say: 'Chưa đặt', x: -80, startX: -80 },
      },
    ],
    scripts: [
      [
        0,
        ['receive', 'Về'],
        ['set', 'i', 1],
        ['set', 'Còn', 1],
        ['set', 'Đi', 0],
        ['set', 'Cô', 0],
        ['set', 'Trước', 0],
        ['wipe', 'Dãy'],
        [
          'repeat',
          ['length', 'Lối'],
          [
            ['set', 'Ô', ['item', ['var', 'i'], 'Lối']],
            [
              'either',
              ['=', ['var', 'Còn'], 1],
              [
                [
                  'either',
                  ['=', ['var', 'Ô'], 1],
                  [['add', 'Đi', 1], ['push', ['var', 'Trước'], 'Dãy'], ['set', 'Trước', ['var', 'i']]],
                  [['set', 'Còn', 0], ['add', 'Cô', 1]],
                ],
              ],
              [['add', 'Cô', 1]],
            ],
            ['add', 'i', 1],
          ],
        ],
        ['go', ['-', ['×', ['var', 'Đi'], 40], 80], -20],
        ['say', ['join', 'Về ', ['var', 'Đi']]],
      ],
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Đi', 0],
        ['set', 'Cô', 0],
        ['set', 'Trước', 0],
        ['wipe', 'Dãy'],
        ['wipe', 'Lối'],
        ['go', -80, -20],
        ['say', 'Đặt chốt'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['length', 'Lối'], 0],
          [['say', 'Chưa đặt']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Về']]]],
        ],
      ],
      [3, ['click'], ['push', 1, 'Lối']],
      [1, ['click'], ['push', 0, 'Lối']],
      [2, ['flag'], ['go', 140, -50]],
      [3, ['flag'], ['go', 20, 20]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Còn' && r[2] === 0),
      kind: 'variable',
      wrong: ['set', 'Còn', 1],
    }),
    expect: { Khóa: 1, Còn: 0, Đi: 2, Cô: 3, Trước: 2, list: '0,1', say: 'Về 2', x: 0, startX: -80 },
    criteria: [
      'Ô mở nối với trường thì được đánh dấu đi được',
      'Mỗi ô đi được nhớ ô ngay trước',
      'Gặp ô chặn thì phần còn lại bị cô lập',
      'Lối về an toàn · chốt không cắt',
      'Đổi đặt hết đường thành còn đi để xe vượt qua ô chặn.',
    ],
    hint: 'Chốt không cắt:Đổi đặt hết đường thành còn đi.',
  },
  {
    id: 'S497',
    pixar: [['ban-nho', 'ro-bot-nho', 'dong-ho', '@truong', '@sach'], 'bang-lop-hoc'],
    actors: ['Bạn nhỏ', 'Rô-bốt', 'Đồng hồ', 'Trường học', 'Sách'],
    positions: [[-40, -10], [90, 30], [-140, 70], [130, -40], [-20, 50]],
    sizes: [36, 36, 36, 40, 40],
    layers: [5, 4, 3, 1, 2],
    vars: ['Khóa', 'Còn', 'Xếp', 'Đổi', 'i', 'Lớp', 'Thầy', 'Trùng', 'Thầy1', 'Thầy2', 'Giờ', 'Món'],
    hiddenVars: ['Khóa', 'i', 'Lớp', 'Thầy', 'Trùng', 'Món'],
    lists: { Dãy: [], Đơn: [] },
    guide: 'Bấm Sách, Rô-bốt hoặc Trường học để gửi đơn, rồi bấm Bạn nhỏ. Sách cần 4 máy và thầy 1, rô-bốt cần 3 máy và thầy 2, trường cần 2 máy nhưng trùng thầy 1. Đủ máy và thầy chưa có tiết thì được xếp. Chưa chọn thì được nhắc.',
    gestures: [
      {
        kind: 'clicks',
        steps: [{ actor: 4 }, { actor: 1 }, { actor: 3 }, { actor: 0 }],
        expect: {
          Khóa: 1, Còn: 3, Xếp: 2, Đổi: 1, Thầy1: 1, Thầy2: 2, Giờ: 1, Món: 3, list: '1,1,0', say: 'Xếp 2', x: -40, startX: -40,
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 4 }, { actor: 1 }, { actor: 0 }],
        expect: {
          Khóa: 1, Còn: 3, Xếp: 2, Đổi: 0, Thầy1: 1, Thầy2: 2, Giờ: 0, Món: 2, list: '1,1', say: 'Xếp 2', x: -40, startX: -40,
        },
      },
      {
        kind: 'clicks',
        steps: [{ actor: 0 }],
        expect: {
          Khóa: 0, Còn: 10, Xếp: 0, Đổi: 0, Thầy1: 0, Thầy2: 0, Giờ: 0, Món: 0, list: '', say: 'Chưa chọn', x: -40, startX: -40,
        },
      },
    ],
    scripts: [
      [
        0,
        ['receive', 'Xếp'],
        ['set', 'i', 1],
        [
          'repeat',
          ['var', 'Món'],
          [
            ['set', 'Lớp', ['item', ['var', 'i'], 'Đơn']],
            ['add', 'i', 1],
            ['set', 'Thầy', ['item', ['var', 'i'], 'Đơn']],
            ['add', 'i', 1],
            ['set', 'Trùng', 0],
            ['if', ['=', ['var', 'Thầy'], ['var', 'Thầy1']], [['set', 'Trùng', 1]]],
            ['if', ['=', ['var', 'Thầy'], ['var', 'Thầy2']], [['set', 'Trùng', 1]]],
            [
              'either',
              ['=', ['var', 'Trùng'], 1],
              [['add', 'Đổi', 1], ['push', 0, 'Dãy']],
              [
                [
                  'either',
                  ['>', ['var', 'Lớp'], ['var', 'Còn']],
                  [['add', 'Đổi', 1], ['push', 0, 'Dãy']],
                  [
                    ['add', 'Xếp', 1],
                    ['add', 'Còn', ['-', 0, ['var', 'Lớp']]],
                    ['push', 1, 'Dãy'],
                    ['either', ['=', ['var', 'Thầy1'], 0], [['set', 'Thầy1', ['var', 'Thầy']]], [['set', 'Thầy2', ['var', 'Thầy']]]],
                  ],
                ],
              ],
            ],
          ],
        ],
        ['send', 'Chốt'],
        ['say', ['join', 'Xếp ', ['var', 'Xếp']]],
      ],
      [
        0,
        ['flag'],
        ['set', 'Khóa', 0],
        ['set', 'Còn', 10],
        ['set', 'Xếp', 0],
        ['set', 'Đổi', 0],
        ['set', 'Thầy1', 0],
        ['set', 'Thầy2', 0],
        ['set', 'Giờ', 0],
        ['set', 'Món', 0],
        ['wipe', 'Dãy'],
        ['wipe', 'Đơn'],
        ['go', -40, -10],
        ['say', 'Chọn lớp'],
      ],
      [
        0,
        ['click'],
        [
          'either',
          ['=', ['var', 'Món'], 0],
          [['say', 'Chưa chọn']],
          [['if', ['=', ['var', 'Khóa'], 0], [['set', 'Khóa', 1], ['send', 'Xếp']]]],
        ],
      ],
      [4, ['click'], ['push', 4, 'Đơn'], ['push', 1, 'Đơn'], ['add', 'Món', 1]],
      [1, ['click'], ['push', 3, 'Đơn'], ['push', 2, 'Đơn'], ['add', 'Món', 1]],
      [3, ['click'], ['push', 2, 'Đơn'], ['push', 1, 'Đơn'], ['add', 'Món', 1]],
      [2, ['receive', 'Chốt'], ['set', 'Giờ', ['var', 'Đổi']]],
      [3, ['flag'], ['go', 130, -40]],
    ],
    bug: (scripts) => ({
      path: findPath(scripts, (r) => r[0] === 'set' && r[1] === 'Còn' && r[2] === 10),
      kind: 'variable',
      wrong: ['set', 'Còn', 6],
    }),
    expect: {
      Khóa: 1,
      Còn: 3,
      Xếp: 2,
      Đổi: 1,
      Thầy1: 1,
      Thầy2: 2,
      Giờ: 1,
      Món: 3,
      list: '1,1,0',
      say: 'Xếp 2',
      x: -40,
      startX: -40,
    },
    criteria: [
      'Đơn được nhận khi phòng còn đủ máy',
      'Giáo viên đã có tiết thì đơn bị trùng',
      'Đơn không xếp được thì cần đổi tiết',
      'Xếp lịch phòng máy · phòng còn sáu',
      'Đổi số máy của phòng từ 10 thành 6 để đơn thứ hai không còn chỗ.',
    ],
    hint: 'Phòng còn sáu:Đổi số máy của phòng từ 10 thành 6.',
    printBreak: { 1: 4 },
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
  S133: ['Thẻ số'],
  S143: ['Đồng hồ', 'Rô-bốt'],
  S183: ['Thẻ số'],
  S193: ['Thẻ số', 'Đồng hồ'],
  S233: ['Đồng hồ', 'Bạn nhỏ'],
  S243: ['Đồng hồ', 'Bạn nhỏ', 'Rô-bốt'],
  S283: ['Thẻ số'],
  S293: ['Đồng hồ', 'Thẻ số'],
  S337: ['Đồng hồ'],
  S343: ['Thẻ số', 'Đồng hồ'],
  S387: ['Thẻ số'],
  S393: ['Thẻ số', 'Đồng hồ'],
  S443: ['Đồng hồ'],
  S497: ['Đồng hồ'],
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
  if (lesson.scripts.length < (['S261','S411'].includes(lesson.id) ? 3 : 4) || lesson.scripts.length > 10)
    throw new Error(lesson.id + ' có ' + lesson.scripts.length + ' chồng lệnh');
  if (lesson.gestures?.some(g => g.kind === 'timeline')) {
    // Concurrent hats and glide timing are tested by test.cjs on actual generated SB3.
    // Source generator still enforces block budget, actor names, bug paths and nonempty test cases.
    if (lesson.gestures.length < 3 || lesson.gestures.some(g => !g.steps.length || !Object.keys(g.expect).length)) throw new Error(lesson.id + ' thiếu ca kiểm timeline');
    lesson._count = count; lesson._bugs = bugs; lesson._changed = ['Kiểm VM timeline'];
    return count;
  }
  const { first, second } = play(lesson);
  for (const [k, v] of Object.entries(lesson.expect)) {
    if (String(first[k]) !== String(v) || String(second[k]) !== String(v))
      throw new Error(lesson.id + ' ' + k + ' được ' + first[k] + ' / ' + second[k] + ' muốn ' + v);
  }
  if (lesson.gestures) {
    lesson.gestures.forEach((g, n) => {
      const got = playGesture(lesson, lesson.scripts, g);
      for (const [k, v] of Object.entries(g.expect)) {
        if (String(got.first[k]) !== String(v) || String(got.second[k]) !== String(v))
          throw new Error(
            lesson.id + ' lần ' + n + ' ' + k + ' được ' + got.first[k] + ' / ' + got.second[k] + ' muốn ' + v,
          );
      }
    });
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
      round: lesson.gestures
        ? {
            mode: 'gesture',
            target: lesson.dragActor || 0,
            taps: 1,
            guide: lesson.guide,
            call: row[9],
            alt: 4,
            gestures: lesson.gestures,
          }
        : { mode: 'click', target: 0, taps: 2, guide: lesson.guide, call: row[9], alt: 4 },
    };
    if (lesson.printBreak) body.printBreak = lesson.printBreak;
    if (lesson.dense) body.dense = true;
    if (lesson.music) body.music = true;
    if (lesson.pen) body.pen = true;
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

// D: keep the planned educational mechanism, not merely a successful canned action.
const fixesD = {
 S321: {
  positions:[[-40,20],[80,40],[-80,-30]],
  vars:['Sát','Điểm','Kỷ lục'],
  hiddenVars:[],
  guide:'Bóng tự chạy ngang qua tâm. Chạm Bóng đang chạy: lệch mỗi 8 đơn vị mất một điểm. Tâm được 10 điểm, rìa 0 điểm. Chạm nhiều lần, giữ điểm cao nhất. Cờ xanh chơi lại.',
  scripts:[
   [2,['flag'],['set','Sát',0],['set','Điểm',0],['set','Kỷ lục',0],['go',-80,-30],['loop',[['dx',8],['if',['>',['pos'],80],[['x',-80]]],['wait',0.22]]]],
   [2,['click'],['set','Sát',['math','abs',['pos']]],['set','Điểm',['-',10,['/', ['var','Sát'],8]]],['if',['>',['var','Điểm'],['var','Kỷ lục']],[['set','Kỷ lục',['var','Điểm']]]],['say',['join','Điểm ',['var','Điểm']]]],
   [0,['flag']], [1,['flag']]
  ],
  gestures:[
   {kind:'timeline',steps:[{waitX:{actor:2,x:-48}},{actor:2},{waitX:{actor:2,x:0}},{actor:2}],expect:{Sát:0,Điểm:10,'Kỷ lục':10,say:'Điểm 10'}},
   {kind:'timeline',steps:[{waitX:{actor:2,x:48}},{actor:2}],expect:{Sát:48,Điểm:4,'Kỷ lục':4,say:'Điểm 4'}},
   {kind:'timeline',steps:[{waitX:{actor:2,x:-72}},{actor:2},{waitX:{actor:2,x:0}},{actor:2},{waitX:{actor:2,x:64}},{actor:2}],expect:{Sát:64,Điểm:2,'Kỷ lục':10,say:'Điểm 2'}}
  ],
  bug:scripts=>({path:findPath(scripts,r=>r[0]==='-'&&r[1]===10),kind:'variable',wrong:['-',0,['/',['var','Sát'],8]]}),
  criteria:['Bóng tự đi qua tâm sân','Chạm ở tâm đạt điểm tối đa; càng lệch càng ít điểm','Kỷ lục không giảm khi lần chạm sau xa tâm','Chạm đúng lúc · thang điểm sai','Đổi 10 thành 0 để mọi lần chạm bị tính thiếu 10 điểm.'],
  hint:'Thang điểm sai:Đổi số trừ từ 10 thành 0.'
 },
 S379: {
  positions:[[-30,-100],[40,-80],[80,130]],
  vars:['Giỏ','Nước'],
  hiddenVars:[],
  guide:'Ngọc tự rơi luân phiên hai phía. Di chuyển con trỏ để đưa giỏ ngay dưới Ngọc khi chạm đáy; hứng được cộng 1, bỏ lỡ làm nước dâng. Hứng đủ 3 trước khi bỏ lỡ 2 thì qua màn; nếu nước lên vạch thì ngập. Cờ xanh chơi lại.',
  scripts:[
   [0,['flag'],['loop',[['go',['mx'],-100]]]],
   [2,['flag'],['set','Giỏ',0],['set','Nước',0],['go',80,130],
    ['until',['hoặc',['>',['var','Giỏ'],2],['>',['var','Nước'],1]],
     [['go',['-',0,['pos']],130],['glide',1.2,['pos'],-100],
      ['either',['<',['distance','Giỏ sao'],25],[['add','Giỏ',1]],[['add','Nước',1]]]]],
    ['either',['>',['var','Giỏ'],2],[['say','Qua màn']],[['say','Ngập']]]],
   [1,['flag'],['loop',[['go',40,['+',-80,['×',['var','Nước'],40]]]]]],
   [0,['flag']]
  ],
  gestures:[
   {kind:'timeline',steps:[{mouse:[-70,-100]},{waitVar:{Giỏ:1}},{mouse:[70,-100]},{waitVar:{Giỏ:2}},{mouse:[-70,-100]},{waitVar:{Giỏ:3}}],expect:{Giỏ:3,Nước:0,say:'Qua màn',otherY:-80}},
   {kind:'timeline',steps:[{mouse:[0,-100]},{waitVar:{Nước:1}},{mouse:[70,-100]},{waitVar:{Giỏ:1}},{mouse:[-70,-100]},{waitVar:{Giỏ:2}},{mouse:[70,-100]},{waitVar:{Giỏ:3}}],expect:{Giỏ:3,Nước:1,say:'Qua màn',otherY:-40}},
   {kind:'timeline',steps:[{mouse:[0,-100]},{waitVar:{Nước:2}}],expect:{Giỏ:0,Nước:2,say:'Ngập',otherY:0}}
  ],
  bug:scripts=>({path:findPath(scripts,r=>r[0]==='<'&&r[2]===25),kind:'condition',wrong:['<',['distance','Giỏ sao'],5]}),
  criteria:['Ngọc tự rơi từ trên xuống luân phiên trái phải','Hứng thật khi giỏ dưới Ngọc, hụt khi giỏ ở xa','Mỗi lần hụt nước dâng, đạt 3 ngọc trước 2 lần hụt mới thắng','Mưa ngọc · vùng hứng quá nhỏ','Đổi vùng hứng 25 thành 5 để giỏ bị hụt khi lệch 10.'],
  hint:'Vùng hứng quá nhỏ:Đổi khoảng cách 25 thành 5.'
 },

 S261: {
  positions: [[-30,40],[20,40],[20,40]],
  guide: 'Giữ và kéo Đèn tới Bạn nhỏ. Bạn nhỏ chỉ hiện khi đèn cách tâm bạn dưới 25; kéo xa thì bạn ẩn. Cờ xanh đặt lại đèn ngoài vùng.',
  scripts: [
   [0,['flag'],['go',-30,40]],
   [0,['flag'],['loop',[['if',['pressed'],[['go',['mx'],40]]]]]],
   [1,['flag'],['loop',[['either',['<',['distance','Đèn'],25],[['show']],[['hide']]]]]]
  ],
  gestures: [
   {kind:'drag',path:[[-30,40],[-10,40],[10,40]],expect:{x:10,y:40,startX:-30,otherVisible:1}},
   {kind:'drag',path:[[-30,40],[0,40],[20,40]],expect:{x:20,y:40,startX:-30,otherVisible:1}},
   {kind:'drag',path:[[-30,40],[10,40],[50,40]],expect:{x:50,y:40,startX:-30,otherVisible:0}}
  ],
  bug:scripts=>({path:findPath(scripts,r=>r[0]==='<'&&r[2]===25),kind:'variable',wrong:['<',['distance','Đèn'],5]}),
  criteria:['Kéo đèn gần tâm bạn thì bạn hiện','Kéo xa thì bạn ẩn','Cờ xanh đặt đèn về ngoài vùng sáng','Vùng sáng · thu nhỏ bán kính','Đổi bán kính từ 25 thành 5 để bạn không hiện ở điểm x 10.'],
  hint:'Thu nhỏ bán kính:Đổi bán kính từ 25 thành 5.'
 },
 S411: {
  guide:'Giữ mặt trời kéo dọc. Khi lên qua đường chân trời, mầm đổi sang dáng hướng về nắng và giữ dáng đến khi bấm cờ xanh. Nếu chưa vượt mốc, mầm vẫn ở dáng ban đầu.',
  scripts:[
   [1,['flag'],['wear','Một']],
   [0,['flag'],['go',-40,-50],['loop',[['if',['pressed'],[['go',-40,['my']]]],['if',['>',['height'],0],[['send','Nắng']]]]]],
   [1,['receive','Nắng'],['wear','Hai']]
  ],
  gestures:[
   {kind:'drag',path:[[-40,-50],[-40,10],[-40,40]],expect:{x:-40,y:40,startX:-40,otherWear:2}},
   {kind:'drag',path:[[-40,-50],[-40,-30],[-40,-20]],expect:{x:-40,y:-20,startX:-40,otherWear:1}},
   {kind:'drag',path:[[-40,-50],[-40,40],[-40,-20]],expect:{x:-40,y:-20,startX:-40,otherWear:2}}
  ],
  bug:scripts=>({path:findPath(scripts,r=>r[0]==='>'&&r[1][0]==='height'),kind:'condition',wrong:['>',['height'],100]}),
  criteria:['Mặt trời vượt mốc thì mầm đổi dáng','Dưới mốc thì mầm ở dáng ban đầu','Mầm giữ dáng sau lần đầu vượt mốc; cờ xanh đặt lại','Nắng đầu ngày · mốc quá cao','Đổi mốc 0 thành 100 để mầm không đổi dáng khi mặt trời vừa lên.'],
  hint:'Mốc quá cao:Đổi mốc 0 thành 100.'
 },
 S461: {
  guide:'Cờ xanh: ngày in và ngày tham quan đều là 5. Bấm Bạn nhỏ để đổi ngày tham quan thêm 1; bấm Vé A để so ngày. Khóa báo hợp lệ khi trùng, vé nhắc ngày được vào khi lệch.',
  scripts:[
   [0,['flag'],['set','In',5],['set','Hôm',5]],
   [0,['click'],['add','Hôm',1]],
   [2,['click'],['either',['=',['var','In'],['var','Hôm']],[['send','Mở']],[['say',['join','Vào ngày ',['var','In']]]]]],
   [1,['receive','Mở'],['say','Hợp lệ']]
  ],
  gestures:[
   {kind:'clicks',steps:[{actor:2}],expect:{In:5,Hôm:5,say:'Hợp lệ',x:-40,startX:-40,other:70}},
   {kind:'clicks',steps:[{actor:0},{actor:2}],expect:{In:5,Hôm:6,say:'Vào ngày 5',x:-40,startX:-40,other:70}},
   {kind:'clicks',steps:[{actor:0},{actor:0},{actor:2}],expect:{In:5,Hôm:7,say:'Vào ngày 5',x:-40,startX:-40,other:70}}
  ],
  bug:scripts=>({path:findPath(scripts,r=>r[0]==='set'&&r[1]==='Hôm'),kind:'variable',wrong:['set','Hôm',6]}),
  criteria:['Ngày in được so với ngày tham quan do người chơi thay đổi','Trùng ngày thì khóa báo hợp lệ','Lệch ngày thì vé nhắc ngày được vào','Vé vào cổng · lệch một ngày','Đổi ngày tham quan ban đầu từ 5 thành 6 để vé không trùng.'],
  hint:'Lệch một ngày:Đổi ngày tham quan ban đầu từ 5 thành 6.'
 }
};
for (const lesson of lessons) if (fixesD[lesson.id]) {
 Object.assign(lesson, fixesD[lesson.id]);
 lesson.expect = lesson.gestures[0].expect;
 console.log('D count',lesson.id,blockCount(lesson.scripts));
}

emit();
