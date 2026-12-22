// Mỗi hàng khai báo mã Scratch, nhãn hiển thị và các đầu vào theo thứ tự.
const spec = {
  flag: ['event_whenflagclicked', 'Khi bấm vào ⚑'],
  key: ['event_whenkeypressed', 'khi bấm phím %1', '#KEY_OPTION'],
  receive: ['event_whenbroadcastreceived', 'khi nhận %1', '#BROADCAST_OPTION'],
  send: ['event_broadcastandwait', 'phát tin %1 và đợi', 'BROADCAST_INPUT'],
  go: ['motion_gotoxy', 'đi tới điểm x: %1 y: %2', 'X', 'Y'],
  glide: ['motion_glidesecstoxy', 'lướt trong %1 giây tới điểm x: %2 y: %3', 'SECS', 'X', 'Y'],
  x: ['motion_setx', 'đặt x bằng %1', 'X'],
  dx: ['motion_changexby', 'thay đổi x một lượng %1', 'DX'],
  dy: ['motion_changeyby', 'thay đổi y một lượng %1', 'DY'],
  pos: ['motion_xposition', 'tọa độ x'],
  height: ['motion_yposition', 'tọa độ y'],
  dir: ['motion_pointindirection', 'đặt hướng bằng %1', 'DIRECTION'],
  move: ['motion_movesteps', 'di chuyển %1 bước', 'STEPS'],
  turn: ['motion_turnright', 'xoay ↻ %1 độ', 'DEGREES'],
  say: ['looks_say', 'nói %1', 'MESSAGE'],
  show: ['looks_show', 'hiện'],
  hide: ['looks_hide', 'ẩn'],
  size: ['looks_setsizeto', 'đặt kích thước thành %1 %', 'SIZE'],
  grow: ['looks_changesizeby', 'đổi kích thước một lượng %1', 'CHANGE'],
  effect: ['looks_seteffectto', 'đặt hiệu ứng %1 bằng %2', '#EFFECT', 'VALUE'],
  play: ['sound_playuntildone', 'phát âm thanh %1 đến hết', 'SOUND_MENU'],
  clear: ['pen_clear', 'Xóa tất cả'],
  up: ['pen_penUp', 'nhấc bút'],
  down: ['pen_penDown', 'đặt bút'],
  width: ['pen_setPenSizeTo', 'đặt kích thước bút vẽ bằng %1', 'SIZE'],
  ask: ['sensing_askandwait', 'hỏi %1 và đợi', 'QUESTION'],
  answer: ['sensing_answer', 'trả lời'],
  mx: ['sensing_mousex', 'tọa độ x con trỏ chuột'],
  my: ['sensing_mousey', 'tọa độ y con trỏ chuột'],
  timer: ['sensing_timer', 'đồng hồ bấm giờ'],
  reset: ['sensing_resettimer', 'đặt lại đồng hồ bấm giờ'],
  wait: ['control_wait', 'đợi %1 giây', 'DURATION'],
  repeat: ['control_repeat', 'lặp lại %1', 'TIMES', 'SUBSTACK'],
  until: ['control_repeat_until', 'lặp lại cho đến khi %1', 'CONDITION', 'SUBSTACK'],
  loop: ['control_forever', 'liên tục', 'SUBSTACK'],
  if: ['control_if', 'nếu %1 thì', 'CONDITION', 'SUBSTACK'],
  either: ['control_if_else', 'nếu %1 thì', 'CONDITION', 'SUBSTACK', 'SUBSTACK2'],
  clone: ['control_create_clone_of', 'tạo bản sao của %1', 'CLONE_OPTION'],
  start: ['control_start_as_clone', 'khi tôi bắt đầu là một bản sao'],
  remove: ['control_delete_this_clone', 'xóa bản sao này'],
  set: ['data_setvariableto', 'đặt %1 thành %2', '#VARIABLE', 'VALUE'],
  add: ['data_changevariableby', 'thay đổi %1 một lượng %2', '#VARIABLE', 'VALUE'],
  item: ['data_itemoflist', 'phần tử thứ %1 của %2', 'INDEX', '#LIST'],
  length: ['data_lengthoflist', 'kích thước của %1', '#LIST'],
  define: ['procedures_definition', 'định nghĩa %1', 'custom_block'],
  call: ['procedures_call', '%1', 'procedure'],
  join: ['operator_join', 'kết hợp %1 %2', 'STRING1', 'STRING2'],
  math: ['operator_mathop', '%1 của %2', '#OPERATOR', 'NUM'],
  random: ['operator_random', 'lấy ngẫu nhiên từ %1 đến %2', 'FROM', 'TO'],
};
for (const [sign, name] of Object.entries({
  '+': 'add',
  '-': 'subtract',
  '×': 'multiply',
  '/': 'divide',
  '>': 'gt',
  '<': 'lt',
  '=': 'equals',
  hoặc: 'or',
})) {
  const prefix = ['+', '-', '×', '/'].includes(sign) ? 'NUM' : 'OPERAND';
  spec[sign] = ['operator_' + name, '%1 ' + sign + ' %2', prefix + '1', prefix + '2'];
}
const fault = (correct, wrong) => ({ correct, wrong });
const choose = (arg, broken) => (arg?.correct !== undefined ? arg[broken ? 'wrong' : 'correct'] : arg);
const variableId = (name) => 'v_' + name;
const listId = (name) => 'l_' + name;
const messageId = (name) => 'm_' + name;
function compile(scripts, actor, broken, messages) {
  const blocks = {};
  let count = 0;
  function create(opcode, parent, shadow = false) {
    const id = 'a' + actor + 'b' + ++count;
    blocks[id] = { opcode, parent, shadow, topLevel: !parent, next: null, inputs: {}, fields: {} };
    return id;
  }
  function chain(rows, parent) {
    let first, last;
    for (const row of rows) {
      const id = build(row, last || parent);
      if (last) blocks[last].next = id;
      else first = id;
      last = id;
    }
    return first;
  }
  function build([key, ...args], parent) {
    const [opcode, , ...slots] = spec[key];
    const id = create(opcode, parent);
    const b = blocks[id];
    slots.forEach((slot, i) => {
      const v = choose(args[i], broken);
      if (slot.startsWith('#')) {
        const field = slot.slice(1);
        const ref = { VARIABLE: variableId, LIST: listId, BROADCAST_OPTION: messageId }[field];
        b.fields[field] = ref ? [v, ref(v)] : [v];
      } else if (slot.startsWith('SUBSTACK')) {
        b.inputs[slot] = [2, chain(v, id)];
      } else if (slot === 'custom_block' || slot === 'procedure') {
        const mutation = { tagName: 'mutation', children: [], proccode: v, argumentids: '[]', warp: 'false' };
        if (key === 'define') {
          const proto = create('procedures_prototype', id, true);
          blocks[proto].mutation = { ...mutation, argumentnames: '[]', argumentdefaults: '[]' };
          b.inputs[slot] = [1, proto];
        } else b.mutation = mutation;
      } else if (slot === 'BROADCAST_INPUT') {
        messages[messageId(v)] = v;
        b.inputs[slot] = [1, [11, v, messageId(v)]];
      } else if (slot === 'CLONE_OPTION' || slot === 'SOUND_MENU') {
        const sub = create(key === 'clone' ? 'control_create_clone_of_menu' : 'sound_sounds_menu', id, true);
        blocks[sub].fields[slot] = [v];
        b.inputs[slot] = [1, sub];
      } else {
        const string = /^(MESSAGE|QUESTION|VALUE|OPERAND.|STRING.)$/.test(slot);
        const type = string ? 10 : slot === 'TIMES' ? 6 : slot === 'DIRECTION' ? 8 : 4;
        if (Array.isArray(v)) {
          const expr = v[0] === 'var' ? [12, v[1], variableId(v[1])] : build(v, id);
          b.inputs[slot] =
            slot === 'CONDITION' || key === 'hoặc' ? [2, expr] : [3, expr, [type, string ? '' : '0']];
        } else b.inputs[slot] = [1, [type, String(v)]];
      }
    });
    return id;
  }
  let x = 36;
  for (const [index, ...rows] of scripts)
    if (index === actor) {
      Object.assign(blocks[chain(rows, null)], { x, y: 40 });
      x += Math.max(410, JSON.stringify(rows).length * 3);
    }
  return blocks;
}
function pack(p, broken = false, lesson = lessons[p.id]) {
  const files = new Map(),
    messages = {},
    monitors = [];
  function asset(data, format, name, props) {
    const assetId = typeof data === 'string' ? D1Zip.md5Str(data) : D1Zip.md5Bytes(data);
    const md5ext = assetId + '.' + format;
    files.set(md5ext, data);
    return { assetId, md5ext, dataFormat: format, name, ...props };
  }
  const targets = ['Stage', ...p.actors].map((name, i) => {
    const isStage = i === 0;
    const art = isStage ? scene(p.index) : sprite(p.index, i - 1);
    const target = {
      name,
      isStage,
      variables: {},
      lists: {},
      broadcasts: {},
      blocks: isStage ? {} : compile(lesson.scripts, i - 1, broken, messages),
      comments: {},
      currentCostume: 0,
      costumes: [
        asset(art, 'svg', isStage ? 'Sân khấu' : name, {
          bitmapResolution: 1,
          rotationCenterX: isStage ? 240 : 40,
          rotationCenterY: isStage ? 180 : 40,
        }),
      ],
      sounds: [],
      volume: 100,
      layerOrder: i,
    };
    if (isStage) {
      Object.assign(target, {
        broadcasts: messages,
        tempo: 60,
        videoTransparency: 50,
        videoState: 'off',
        textToSpeechLanguage: null,
      });
      for (const v of lesson.vars || []) {
        const id = variableId(v);
        target.variables[id] = [v, 0];
        monitors.push({
          id,
          mode: 'default',
          opcode: 'data_variable',
          params: { VARIABLE: v },
          spriteName: null,
          value: 0,
          width: 0,
          height: 0,
          x: 6,
          y: 6 + 28 * monitors.length,
          visible: true,
          sliderMin: 0,
          sliderMax: 100,
          isDiscrete: true,
        });
      }
      for (const [v, values] of Object.entries(lesson.lists || {})) target.lists[listId(v)] = [v, values];
    } else {
      const [x, y] = lesson.positions?.[i - 1] || [0, 0];
      Object.assign(target, {
        x,
        y,
        size: 100,
        direction: 90,
        visible: true,
        draggable: false,
        rotationStyle: 'all around',
      });
      if (lesson.bell)
        target.sounds.push(asset(bell(), 'wav', 'Chuông', { rate: 22050, sampleCount: 11025 }));
    }
    return target;
  });
  const project = {
    targets,
    monitors,
    extensions: lesson.pen ? ['pen'] : [],
    meta: { semver: '3.0.0', vm: '5.0.300', agent: 'Kho Scratch D1' },
  };
  files.set('project.json', JSON.stringify(project));
  return D1Zip.buildZipBytes(Array.from(files, ([name, data]) => ({ name, data })));
}
