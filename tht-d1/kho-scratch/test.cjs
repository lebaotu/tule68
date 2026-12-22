const assert = require('node:assert/strict'),
  fs = require('node:fs'),
  crypto = require('node:crypto');
const VM = require('scratch-vm'),
  { ScratchStorage } = require('scratch-storage'),
  Zip = require('jszip');
process.chdir(__dirname);
const read = (f) => fs.readFileSync(f, 'utf8');
const load = (f) => require('node:vm').runInThisContext(read(f), { filename: f });
for (const f of ['zip.js', 'generator.js', 'art.js', 'catalog.js']) load(f);
const shapes = new Map();
function scan(text) {
  const words =
    text
      .normalize()
      .toLowerCase()
      .match(/[\p{L}\p{M}]+/gu) || [];
  const banned = 'đập hot game lậu ném trộm bắn'.split(' ');
  for (const w of words) assert(!banned.includes(w), w);
  assert.doesNotMatch(
    ' ' + words.join(' ') + ' ',
    / (sữa lỗi|chương chình|di chuyễn|kiễm tra|điều kiên|kích thướt|xữ lý|khối lênh|thữ thách|nhân vât|lập chình|trò trơi) /,
  );
}
async function inspect(bytes, p) {
  const zip = await Zip.loadAsync(bytes, { checkCRC32: true });
  const json = await zip.file('project.json').async('string');
  scan(json);
  const { targets } = JSON.parse(json);
  const stage = targets[0],
    shape = [];
  for (const t of targets) {
    assert(t.costumes.length >= (p.n ? 2 : 1));
    if (p.n && !t.isStage)
      assert.deepEqual(
        t.costumes.map((a) => a.name),
        ['Một', 'Hai', 'Ba'],
      );
    if (p.n && t.isStage)
      assert.deepEqual(
        t.costumes.map((a) => a.name),
        ['Ngày', 'Đêm'],
      );
    const procedures = Object.values(t.blocks).filter((b) => b.opcode === 'procedures_prototype');
    for (const proto of procedures) {
      for (const field of JSON.parse(proto.mutation.argumentids)) assert(proto.inputs[field]);
    }
    for (const a of [...t.costumes, ...t.sounds]) {
      const data = await zip.file(a.md5ext).async('nodebuffer');
      assert.equal(crypto.createHash('md5').update(data).digest('hex'), a.assetId);
      if (a.dataFormat === 'wav') {
        assert.equal(data.toString('ascii', 8, 12), 'WAVE');
        assert.equal(data.length, 44 + 2 * a.sampleCount);
        assert(data.slice(44).some((n) => n));
      } else assert.match(data.toString(), /^<svg.*<\/svg>$/s);
    }
    const seen = new Set();
    function visit(id, parent) {
      const b = t.blocks[id];
      assert(b && !seen.has(id), id);
      seen.add(id);
      assert.equal(b.parent, parent);
      shape.push(b.opcode);
      if (b.opcode === 'procedures_call') {
        const definition = procedures.find((d) => d.mutation.proccode === b.mutation.proccode);
        assert(definition);
        for (const field of JSON.parse(definition.mutation.argumentids)) assert(b.inputs[field]);
      }
      for (const [k, values] of Object.entries(b.fields)) {
        const [name, ref] = values;
        if (k === 'COSTUME') assert(t.costumes.some((a) => a.name === name));
        if (k === 'BACKDROP') assert(stage.costumes.some((a) => a.name === name));
        if (k === 'TOUCHINGOBJECTMENU' && !name.startsWith('_')) assert(targets.some((a) => a.name === name));
        if (k === 'VARIABLE') assert.equal(stage.variables[ref][0], name);
        if (k === 'LIST') assert.equal(stage.lists[ref][0], name);
        if (k === 'SOUND_MENU') assert(t.sounds.some((a) => a.name === name));
        if (k === 'BROADCAST_OPTION') assert.equal(stage.broadcasts[ref], name);
      }
      for (const [slot, [, value]] of Object.entries(b.inputs)) {
        shape.push(slot);
        if (slot === 'SOUND_MENU') assert.equal(t.blocks[value].opcode, 'sound_sounds_menu');
        if (typeof value === 'string') visit(value, id);
        else if (value[0] === 12) assert.equal(stage.variables[value[2]][0], value[1]);
      }
      if (b.next) visit(b.next, id);
    }
    for (const [id, b] of Object.entries(t.blocks))
      if (b.topLevel) {
        assert.match(b.opcode, /^(event_when|procedures_definition|control_start_as_clone)/);
        visit(id, null);
      }
    assert.equal(seen.size, Object.keys(t.blocks).length);
  }
  shapes.set(p.id, shape);
}
async function run(p, bytes) {
  await inspect(bytes, p);
  const vm = new VM(),
    r = vm.runtime;
  vm.attachStorage(new ScratchStorage());
  if (p.n && p.index === 2) {
    r.audioEngine = { decodeSoundPlayer: async () => ({}) };
    await vm.extensionManager.loadExtensionURL('music');
    r.audioEngine = null;
  }
  await vm.loadProject(bytes);
  const [stage, a, b] = r.targets;
  const value = (name) => stage.variables[variableId(name)].value;
  let time = Date.now(),
    last = '',
    sounds = 0;
  const lines = [],
    log = [];
  r.on('SAY', (_, type, s) => {
    if (s) {
      last = String(s);
      log.push(last);
    }
  });
  // Mô phỏng riêng kích thước trang phục, ghi nhận yêu cầu phát âm và nét vẽ.
  if (p.id === 'S051')
    a.renderer = {
      getCurrentSkinSize: () => [80, 80],
      updateDrawableDirectionScale() {},
      updateDrawableEffect() {},
    };
  if (p.index === 2)
    a.sprite.soundBank = {
      playSound() {
        sounds++;
      },
      stopAllSounds() {},
      setEffects() {},
      stop() {},
    };
  if (p.index === 3)
    r.renderer = {
      createPenSkin: () => 1,
      createDrawable: () => 1,
      updateDrawableSkinId() {},
      penPoint() {},
      penClear() {},
      penLine(...args) {
        lines.push(args.slice(2));
      },
      draw() {},
    };

  // Đồng hồ ảo tăng 34 ms mỗi khung. Trong khung vẫn tăng nhẹ để bộ lập lịch có thể nhường lượt.
  const realNow = Date.now;
  Date.now = () => (time += 0.003);
  r.updateCurrentMSecs = () => {
    r.currentMSecs = time;
  };
  r.currentStepTime = 1;
  function tick(n = 1) {
    for (let i = 0; i < n; i++) {
      time += 34;
      r._step();
    }
  }
  function key(key = ' ') {
    for (const isDown of [true, false]) vm.postIOData('keyboard', { key, isDown });
    tick(3);
  }
  function mouse(x, y = 0) {
    vm.postIOData('mouse', { canvasWidth: 480, canvasHeight: 360, x: x + 240, y: 180 - y });
    tick(5);
  }
  try {
    vm.greenFlag();
    tick(5);
    if (p.n) {
      const l = lessons[p.id];
      // Cảm biến hình học mô phỏng ở điểm thử có giao nhau rõ ràng.
      a.isTouchingObject = (target) =>
        target === '_edge_' ? Math.abs(a.x) >= 210 : Math.hypot(a.x - b.x, a.y - b.y) < 45;
      a.isTouchingColor = () => Math.abs(a.x - 100) < 30 && Math.abs(a.y - 60) < 30;
      mouse(100, 60);
      vm.postIOData('keyboard', { key: 'ArrowRight', isDown: true });
      key();
      tick(50);
      r.emit('ANSWER', '6');
      await new Promise((resolve) => setImmediate(resolve));
      tick(240);
      const state = {
        x: a.x,
        y: a.y,
        dir: a.direction,
        otherY: b?.y,
        other: b?.x,
        wear: a.currentCostume + 1,
        back: stage.currentCostume + 1,
        say: last,
        effect: a.effects.color,
        clones: r.targets.filter((t) => !t.isOriginal).length,
        lines: lines.length,
        sounds,
        tempo: stage.tempo,
        visible: +a.visible,
        list: stage.variables[listId('Dãy')]?.value.join(','),
      };
      for (const v of l.vars) state[v] = value(v);
      return Object.entries(l.tests).map(([k, v]) => {
        v = v.replaceAll('_', ' ');
        const ok =
          k === 'seen' ? log.includes(v) : String(state[k]) === v || Math.abs(+state[k] - Number(v)) < 0.01;
        if (!ok && process.env.DEBUG_TEST) console.log(p.id, k, v, state[k]);
        return ok;
      });
    }
    switch (p.id) {
      case 'S001':
        key();
        tick(32);
        const east = a.x === 140 && a.y < 0;
        tick(35);
        return [east, a.y === 80, last === 'Đã cập bến!'];
      case 'S051':
        key();
        tick(50);
        return [a.size === 150, log.includes('Nắng lên rồi!'), last === 'Mình đã lớn!'];
      case 'S101':
        key();
        tick(100);
        return [sounds === 2, value('Nhịp') === 2, a.direction === 90, last === 'Hết một ô nhịp!'];
      case 'S151':
        key();
        tick(50);
        return [lines.length === 4, Math.abs(a.x + 80) < 0.01, Math.abs(a.y - 80) < 0.01, a.direction === 90];
      case 'S201':
        key();
        r.emit('ANSWER', '4');
        await new Promise((resolve) => setImmediate(resolve));
        tick(5);
        return [+value('Số quả') === 4, +value('Tiền') === 12, last === '12 nghìn đồng'];
      case 'S251':
        tick(20);
        mouse(0, 50);
        const warm = last === 'Nóng!';
        mouse(0, -50);
        return [warm, last === 'Mát!', a.effects.color === 65];
      case 'S301':
        for (let i = 0; i < 260; i++) {
          const x = value('Điểm') === 1 && i < 110 ? (b.x > 0 ? -200 : 200) : b.x;
          vm.postIOData('mouse', { canvasWidth: 480, canvasHeight: 360, x: x + 240, y: 180 });
          tick();
        }
        return [a.y === -120, !b.visible, value('Điểm') === 2, last === 'Bạn hứng được 2 sao!'];
      case 'S351': {
        const clones = () => r.targets.filter((t) => !t.isOriginal).length;
        const first = clones() === 3;
        for (const x of [-130, 0, 130]) mouse(x, -70);
        tick(10);
        const second = +value('Tầng') === 2 && clones() === 3;
        for (const x of [-130, 0, 130]) mouse(x, 70);
        tick(10);
        const won = value('Điểm') === 6 && last === 'Đủ sáu viên!';
        mouse(200, 140);
        vm.greenFlag();
        tick(620);
        return [first, second, won, last === 'Hết giờ!' && clones() === 0];
      }
      case 'S401':
        for (let i = 0; i < 6; i++) key('ArrowRight');
        const noon = Math.abs(a.x) < 0.01 && a.y === 120;
        for (let i = 0; i < 7; i++) key('ArrowRight');
        return [noon, value('Giờ') === 18, Math.abs(a.x - 170) < 0.01];
      case 'S451':
        key();
        tick(90);
        return [
          value('Thứ tự') === 6,
          value('Số kiện nặng') === 3,
          log.includes('5 kg'),
          last === 'Đã kiểm tra xong!',
        ];
      default:
        throw Error(p.id);
    }
  } finally {
    Date.now = realNow;
    r.renderer = null;
    a.renderer = null;
    a.sprite.soundBank = null;
    vm.quit();
  }
}
function similarity(a, b) {
  let row = Array.from({ length: b.length + 1 }, (_, i) => i);
  a.forEach((s, i) => {
    const next = [i + 1];
    b.forEach((t, j) => next.push(Math.min(row[j] + (s !== t), row[j + 1] + 1, next[j] + 1)));
    row = next;
  });
  return 1 - row[b.length] / Math.max(a.length, b.length);
}
(async () => {
  for (const f of ['app.js', 'index.html', 'catalog.js', 'generator.js', 'art.js']) scan(read(f));
  assert.doesNotMatch(read('style.css'), /blur\s*\(|backdrop-filter|https?:/i);
  assert.doesNotMatch(read('index.html') + read('app.js'), /https?:|fetch\s*\(/i);
  for (const p of catalog) {
    console.log('Kiểm', p.id);
    load('data/' + p.id + '.js');
    if (p.n) {
      const row = pixarArt[p.id];
      assert(row, p.id + ' thiếu bảng đồ họa');
      load('do-hoa/pixar3d/phong-nen/' + row[1] + '.js');
      for (const c of row[0]) load('do-hoa/pixar3d/nhan-vat/' + c + '.js');
      assert(pixarReady(p), p.id + ' chưa nạp đủ hình Pixar');
    }
    const lesson = lessons[p.id];
    scan(JSON.stringify(lesson));
    const { steps, scripts, fix } = lesson;
    assert(steps.length >= 4 && steps.length <= 10 && lesson.extra.length === 2 && lesson.score.length === 4);
    scripts.forEach((s, i) =>
      assert.deepEqual(
        steps.filter(([index]) => index === i).flatMap(([, start, end]) => s.slice(1).slice(start, end)),
        s.slice(1),
      ),
    );
    const count = lesson.count || 1;
    const numeric = JSON.stringify(scripts).match(/"correct":/g)?.length || 0;
    assert.equal(count, numeric + (lesson.bugs?.length || 0));
    assert(count >= (p.level >= 3 ? 2 : 1) && count <= 3);
    const complete = pack(p),
      broken = pack(p, true);
    const good = await run(p, complete),
      bad = await run(p, broken);
    // Phục hồi từng thao tác theo đường dẫn được dùng để in đáp án.
    const repair = JSON.parse(JSON.stringify(lesson.bugs ? distort(lesson) : scripts), (_, v) => v);
    for (const { path, kind } of lesson.bugs || []) {
      const i = path.at(-1),
        parent = (a) => path.slice(0, -1).reduce((t, k) => t[k], a);
      const rows = parent(repair),
        old = parent(scripts);
      if (kind === 'omit') rows.splice(i, 0, old[i]);
      else if (kind === 'swap') [rows[i], rows[i + 1]] = [rows[i + 1], rows[i]];
      else if (kind === 'out') rows[i][2].push(rows.splice(i + 1, 1)[0]);
      else rows[i] = old[i];
    }
    const fixedBytes = pack(p, false, { ...lesson, scripts: repair });
    const project = async (bytes) => (await Zip.loadAsync(bytes)).file('project.json').async('string');
    assert.equal(await project(fixedBytes), await project(complete));
    const fixed = await run(p, fixedBytes);
    console.log(p.id, good, bad, fixed);
    assert(good.length >= 2 && good.every(Boolean) && bad.includes(false) && fixed.every(Boolean), p.id);
  }
  for (let g = 0; g < 10; g++) {
    const group = catalog.filter((p) => p.index === g);
    assert.deepEqual(
      group.map((p) => p.id),
      Array.from({ length: 10 }, (_, i) => 'S' + String(g * 50 + i + 1).padStart(3, '0')),
    );
    assert(group.filter((p) => !lessons[p.id].bugs?.length).length <= group.length / 4);
    for (let i = 2; i < group.length; i++) {
      for (const target of [0, 1])
        assert.notEqual(illustrate(group[i], target, 0), illustrate(group[i - 1], target, 0));
    }
  }
  const pairs = [];
  for (const [id, a] of shapes)
    for (const [other, b] of shapes) if (id < other && similarity(a, b) >= 0.8) pairs.push([id, other]);
  console.log('Cặp giống từ 80%:', pairs);
  assert.equal(pairs.length, 0);
})().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
