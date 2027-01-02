/*
 * Xưởng Gỡ Lỗi — Sa bàn tương tác ngữ nghĩa riêng cho cả 20 hồ sơ.
 * Cập nhật đồng bộ theo từng snapshot của trace, ưu tiên transform/opacity để mượt 60 FPS.
 */
(function (global) {
  'use strict';

  const esc = (s) =>
    String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  function render(container, caseDef, frame, runResult) {
    const state = (frame && frame.state) || {};
    const type = caseDef.vizType || 'bars';

    if (type === 'robot_ray') return renderRobotRay(container, caseDef, state, runResult);
    if (type === 'robot_compass') return renderRobotCompass(container, state);
    if (type === 'lamp') return renderLamp(container, state, runResult);
    if (type === 'stars') return renderStars(container, state, runResult);
    if (type === 'candies') return renderCandies(container, state, runResult);
    if (type === 'clock') return renderClock(container, state, runResult);
    if (type === 'door') return renderDoor(container, state, runResult);
    if (type === 'seeds') return renderSeeds(container, state, runResult);
    if (type === 'grid') return renderGrid(container, state, runResult);
    if (type === 'number_strip') return renderNumberStrip(container, caseDef, state, runResult);
    if (type === 'string_tape') return renderStringTape(container, state, runResult);
    if (type === 'candy_mod') return renderCandyMod(container, state, runResult);
    if (type === 'rect_perimeter') return renderRectPerimeter(container, state, runResult);
    if (type === 'compare_bars') return renderCompareBars(container, state, runResult);
    if (type === 'clock_convert') return renderClockConvert(container, state, runResult);
    if (type === 'digits_split') return renderDigitsSplit(container, state, runResult);
    return renderBars(container, state, runResult);
  }

  function renderRobotRay(el, caseDef, state, runResult) {
    const x = Number(state.x ?? 0);
    const goalX = Number(runResult.expected ?? 0);
    const minVal = -4;
    const maxVal = 12;
    const clamped = Math.max(minVal, Math.min(maxVal, x));
    const toPx = (v) => 28 + ((v - minVal) / (maxVal - minVal)) * 304;
    const rx = toPx(clamped);
    const gx = toPx(Math.max(minVal, Math.min(maxVal, goalX)));

    if (el.dataset.vizId !== caseDef.id + ':ray:' + goalX) {
      el.dataset.vizId = caseDef.id + ':ray:' + goalX;
      const ticks = [];
      for (let v = minVal; v <= maxVal; v += 2) {
        const px = toPx(v);
        ticks.push(`<line x1="${px}" y1="106" x2="${px}" y2="118" stroke="#6aa5a5" stroke-width="${v === 0 ? 2.5 : 1.2}"/>`);
        ticks.push(`<text x="${px}" y="135" text-anchor="middle" font-size="11" fill="#b4dcd7">${v}</text>`);
      }
      el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Sa bàn đường ray robot">
        <rect x="10" y="16" width="340" height="142" rx="14" fill="#10252e" stroke="#36626c"/>
        <line x1="22" y1="112" x2="338" y2="112" stroke="#5d9496" stroke-width="3" stroke-linecap="round"/>
        ${ticks.join('')}
        <g transform="translate(${gx} 112)">
          <line x1="0" y1="0" x2="0" y2="-48" stroke="#f7c57c" stroke-width="2.5"/>
          <path d="M0 -48 L22 -40 L0 -31 Z" fill="#f7c57c"/>
          <circle cx="0" cy="0" r="6" fill="#f7c57c"/>
          <text x="0" y="40" text-anchor="middle" font-size="11" font-weight="800" fill="#f7c57c">Đích ${goalX}</text>
        </g>
        <g class="viz-robot">
          <circle r="18" fill="#183f4a" stroke="#9be9db" stroke-width="2"/>
          <rect x="-11" y="-10" width="22" height="19" rx="5" fill="#8ce8d0"/>
          <circle cx="-4" cy="-2" r="2.2" fill="#16353d"/>
          <circle cx="4" cy="-2" r="2.2" fill="#16353d"/>
          <path d="M-5 4h10" stroke="#16353d" stroke-width="2" stroke-linecap="round"/>
        </g>
        <text class="viz-readout" x="22" y="34" font-size="13" font-weight="800" fill="#e6faf4"></text>
      </svg>`;
    }
    const r = el.querySelector('.viz-robot');
    r.style.transform = `translate(${rx}px, 84px)`;
    el.querySelector('.viz-readout').textContent =
      `Vị trí robot: x = ${x}${x !== clamped ? ' (vượt khung ray!)' : ''} · Đích = ${goalX}`;
  }

  function renderRobotCompass(el, state) {
    const x = Number(state.x ?? 0);
    const y = Number(state.y ?? 0);
    const dir = Number(state['hướng'] ?? 0);
    const cx = Math.max(-5, Math.min(5, x));
    const cy = Math.max(-4, Math.min(4, y));
    const px = 180 + cx * 24;
    const py = 96 - cy * 15;

    if (el.dataset.vizId !== 'compass') {
      el.dataset.vizId = 'compass';
      el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Sa bàn tọa độ x, y và la bàn">
        <defs><pattern id="cgrid" width="24" height="15" patternUnits="userSpaceOnUse"><path d="M24 0H0V15" fill="none" stroke="#284c56" stroke-width="0.9"/></pattern></defs>
        <rect x="12" y="16" width="336" height="146" rx="14" fill="url(#cgrid)" stroke="#3b6872"/>
        <line x1="20" y1="96" x2="340" y2="96" stroke="#7ab3b3" stroke-width="1.8"/>
        <line x1="180" y1="22" x2="180" y2="156" stroke="#7ab3b3" stroke-width="1.8"/>
        <text x="328" y="90" font-size="11" fill="#8ce8d0" font-weight="800">+x</text>
        <text x="24" y="90" font-size="11" fill="#f5a98a" font-weight="800">-x</text>
        <text x="186" y="32" font-size="11" fill="#e6faf4">0°</text>
        <g class="viz-robot">
          <path d="M0 -24 L7 -12 L-7 -12 Z" fill="#f7c57c"/>
          <circle r="15" fill="#183f4a" stroke="#9be9db" stroke-width="2"/>
          <rect x="-9" y="-8" width="18" height="16" rx="4" fill="#8ce8d0"/>
          <circle cx="-3.5" cy="-1.5" r="2" fill="#16353d"/>
          <circle cx="3.5" cy="-1.5" r="2" fill="#16353d"/>
        </g>
        <text class="viz-readout" x="20" y="32" font-size="12" font-weight="800" fill="#e6faf4"></text>
      </svg>`;
    }
    el.querySelector('.viz-robot').style.transform = `translate(${px}px, ${py}px) rotate(${dir}deg)`;
    el.querySelector('.viz-readout').textContent = `x = ${x} · y = ${y} · hướng = ${dir}°`;
  }

  function renderLamp(el, state, runResult) {
    const score = Number(state['điểm'] ?? runResult.input ?? 0);
    const lamp = state['đèn'];
    const hasLamp = typeof lamp === 'number';
    const isGreen = lamp === 1;
    const pct = Math.max(0, Math.min(1, score / 10));
    el.dataset.vizId = 'lamp';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Đèn báo điểm số">
      <rect x="42" y="16" width="84" height="144" rx="22" fill="#0d1e27" stroke="#537f88" stroke-width="2"/>
      <circle cx="84" cy="58" r="25" fill="${hasLamp && !isGreen ? '#ff8b74' : '#3d2828'}" stroke="${hasLamp && !isGreen ? '#ffd3c7' : '#533b3b'}" stroke-width="2"/>
      <circle cx="84" cy="118" r="25" fill="${hasLamp && isGreen ? '#7df0b8' : '#1d3c36'}" stroke="${hasLamp && isGreen ? '#d9ffea' : '#2d564f'}" stroke-width="2"/>
      <text x="152" y="48" font-size="13" fill="#b4dcd7" font-weight="700">Điểm kiểm tra</text>
      <text x="152" y="84" font-size="34" fill="#f7c57c" font-weight="800">${esc(score)}</text>
      <rect x="152" y="98" width="180" height="16" rx="8" fill="#1e3c46"/>
      <rect x="152" y="98" width="${Math.round(180 * pct)}" height="16" rx="8" fill="${score >= 5 ? '#7df0b8' : '#ff9c80'}"/>
      <line x1="242" y1="90" x2="242" y2="122" stroke="#f7c57c" stroke-width="2.5"/>
      <text x="242" y="138" text-anchor="middle" font-size="11" fill="#f7c57c" font-weight="800">Mốc 5</text>
      <text x="152" y="156" font-size="12" fill="#e6faf4">${hasLamp ? (isGreen ? 'Đèn XANH (1) — Đạt mốc' : 'Đèn ĐỎ (0) — Chưa đạt') : 'Đang xét điều kiện...'}</text>
    </svg>`;
  }

  function renderStars(el, state, runResult) {
    const count = Number(state['sao'] ?? 0);
    const target = Number(runResult.expected ?? 0);
    const show = Math.min(Math.max(0, count), 12);
    const stars = [];
    for (let i = 0; i < show; i++) {
      const col = i % 6;
      const row = Math.floor(i / 6);
      const cx = 46 + col * 52;
      const cy = 62 + row * 46;
      const extra = i >= target;
      stars.push(`<path d="M${cx} ${cy - 16}l5 10 11 1.5-8 8 2 11-10-5.5-10 5.5 2-11-8-8 11-1.5Z" fill="${extra ? '#ff9d80' : '#f7c57c'}"/>`);
    }
    el.dataset.vizId = 'stars';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Bảng đếm ngôi sao">
      <rect x="12" y="14" width="336" height="148" rx="14" fill="#10252e" stroke="#36626c"/>
      ${stars.join('') || '<text x="180" y="92" text-anchor="middle" font-size="14" fill="#9bc5c2">Chưa có ngôi sao nào (0)</text>'}
      <text x="24" y="150" font-size="13" font-weight="800" fill="#e6faf4">Đã đếm: ${count} sao · Mục tiêu: ${target} sao${count > target ? ' (thừa sao!)' : ''}</text>
    </svg>`;
  }

  function renderCandies(el, state, runResult) {
    const total = Number(state['tổng'] ?? 0);
    const bag = Number(state['túi'] ?? 0);
    const nBags = Number(runResult.input ?? 0);
    const showBags = Math.min(nBags, 6);
    const bagSvg = [];
    for (let i = 0; i < showBags; i++) {
      const x = 24 + i * 36;
      const active = i + 1 === bag;
      const done = i + 1 < bag;
      bagSvg.push(`<rect x="${x}" y="54" width="28" height="36" rx="7" fill="${active ? '#f7c57c' : done ? '#66c7ad' : '#264954'}" stroke="#89bdbb"/>`);
      bagSvg.push(`<text x="${x + 14}" y="77" text-anchor="middle" font-size="12" font-weight="800" fill="${active || done ? '#142f36' : '#d2ece8'}">+3</text>`);
    }
    el.dataset.vizId = 'candies';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Kho kẹo và các túi kẹo">
      <rect x="10" y="14" width="340" height="148" rx="14" fill="#10252e" stroke="#36626c"/>
      <text x="24" y="38" font-size="12" font-weight="800" fill="#b4dcd7">Các túi kẹo (${nBags} túi, mỗi túi 3 viên)</text>
      ${bagSvg.join('') || '<text x="24" y="76" font-size="13" fill="#9bc5c2">Không có túi nào (n = 0)</text>'}
      <rect x="252" y="36" width="84" height="84" rx="14" fill="#183d47" stroke="#8ce8d0" stroke-width="2"/>
      <text x="294" y="58" text-anchor="middle" font-size="11" fill="#b4dcd7" font-weight="800">TRONG KHO</text>
      <text x="294" y="96" text-anchor="middle" font-size="32" fill="#8ce8d0" font-weight="800">${total}</text>
      <text x="24" y="146" font-size="12" fill="#e6faf4">Mục tiêu: ${runResult.expected} viên</text>
    </svg>`;
  }

  function renderClock(el, state, runResult) {
    const sec = Number(state['giây'] ?? runResult.input ?? 0);
    const angle = (sec % 60) * 6;
    el.dataset.vizId = 'clock';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Đồng hồ bấm giây">
      <circle cx="104" cy="88" r="56" fill="#effaf4" stroke="#6aa5a5" stroke-width="3"/>
      <circle cx="104" cy="88" r="47" fill="#112832"/>
      <g transform="translate(104 88) rotate(${angle})">
        <line x1="0" y1="6" x2="0" y2="-36" stroke="#8ce8d0" stroke-width="4" stroke-linecap="round"/>
      </g>
      <circle cx="104" cy="88" r="5" fill="#f7c57c"/>
      <rect x="184" y="38" width="150" height="72" rx="14" fill="#16353f" stroke="#53868d"/>
      <text x="259" y="62" text-anchor="middle" font-size="11" fill="#b4dcd7" font-weight="800">THỜI GIAN HIỆN TẠI</text>
      <text x="259" y="96" text-anchor="middle" font-size="30" fill="#f7c57c" font-weight="800">${sec} giây</text>
      <text x="184" y="138" font-size="12" fill="#e6faf4">Ban đầu: ${runResult.input}s · Mong đợi: ${runResult.expected}s</text>
    </svg>`;
  }

  function renderDoor(el, state, runResult) {
    const open = Number(state['cửa'] ?? 0) === 1;
    const score = Number(state['điểm'] ?? runResult.input ?? 0);
    el.dataset.vizId = 'door';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Cửa tự động theo điểm">
      <rect x="34" y="20" width="124" height="136" rx="14" fill="#0d222b" stroke="${open ? '#7df0b8' : '#658c94'}" stroke-width="2.5"/>
      <rect x="44" y="30" width="104" height="116" rx="8" fill="${open ? '#1f5b52' : '#10242d'}"/>
      <text x="96" y="92" text-anchor="middle" font-size="15" font-weight="800" fill="#d9ffea">${open ? 'MỞ' : ''}</text>
      <rect x="${open ? 24 : 44}" y="30" width="50" height="116" rx="6" fill="#355e6a" stroke="#8ec4c2" opacity="${open ? 0.5 : 1}"/>
      <rect x="${open ? 118 : 98}" y="30" width="50" height="116" rx="6" fill="#355e6a" stroke="#8ec4c2" opacity="${open ? 0.5 : 1}"/>
      <text x="184" y="54" font-size="12" fill="#b4dcd7" font-weight="800">ĐIỂM HIỆN CÓ</text>
      <text x="184" y="94" font-size="38" fill="#f7c57c" font-weight="800">${score}</text>
      <text x="184" y="124" font-size="13" fill="${score >= 10 ? '#8ce8d0' : '#ffad92'}" font-weight="700">Ngưỡng mở cửa: từ 10 trở lên</text>
      <text x="184" y="148" font-size="12" fill="#e6faf4">Trạng thái cửa: ${open ? 'Mở (1)' : 'Đóng (0)'}</text>
    </svg>`;
  }

  function renderSeeds(el, state, runResult) {
    const seeds = Number(state['hạt'] ?? 1);
    const drawCount = Math.min(Math.max(0, seeds), 32);
    const dots = [];
    for (let i = 0; i < drawCount; i++) {
      const col = i % 8;
      const row = Math.floor(i / 8);
      dots.push(`<circle cx="${44 + col * 34}" cy="${48 + row * 26}" r="8" fill="${i === 0 ? '#f7c57c' : '#8ce8d0'}"/>`);
    }
    el.dataset.vizId = 'seeds';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Hộp hạt nhân đôi">
      <rect x="14" y="14" width="332" height="148" rx="14" fill="#10252e" stroke="#36626c"/>
      ${dots.join('')}
      <text x="26" y="150" font-size="13" font-weight="800" fill="#e6faf4">Số hạt: ${seeds}${seeds > 32 ? ' (hiển thị 32 hạt đại diện)' : ''} · Mong đợi: ${runResult.expected}</text>
    </svg>`;
  }

  function renderGrid(el, state, runResult) {
    const rows = Math.max(1, Math.min(5, Number(runResult.input ?? 2)));
    const curR = Number(state['hàng'] ?? 0);
    const curC = Number(state['cột'] ?? 0);
    const counted = Number(state['đếm'] ?? 0);
    const cols = Math.max(4, curC);
    const cells = [];
    const cw = 42;
    const ch = 22;
    const startX = 28;
    const startY = 24;
    for (let r = 1; r <= rows; r++) {
      for (let c = 1; c <= cols; c++) {
        const isNow = r === curR && c === curC;
        const isBefore = r < curR || (r === curR && c <= curC && curC > 0);
        const isMissingCol = c === 4 && !isBefore && !isNow;
        const fill = isNow ? '#f7c57c' : isBefore ? '#66d1b6' : isMissingCol ? '#2b3944' : '#1b3842';
        cells.push(`<rect x="${startX + (c - 1) * (cw + 6)}" y="${startY + (r - 1) * (ch + 6)}" width="${cw}" height="${ch}" rx="5" fill="${fill}" stroke="${c === 4 ? '#f7c57c' : '#53828a'}" stroke-dasharray="${c === 4 ? '3 2' : ''}"/>`);
      }
    }
    el.dataset.vizId = 'grid';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Lưới ô vuông n hàng 4 cột">
      <rect x="10" y="12" width="340" height="152" rx="14" fill="#10252e" stroke="#36626c"/>
      ${Number(runResult.input) === 0 ? '<text x="180" y="88" text-anchor="middle" font-size="14" fill="#9bc5c2">Lưới 0 hàng (0 ô)</text>' : cells.join('')}
      <text x="24" y="152" font-size="12" font-weight="800" fill="#e6faf4">Đã đếm: ${counted} ô · Cần: ${runResult.expected} ô (${runResult.input} hàng × 4 cột)</text>
    </svg>`;
  }

  function renderNumberStrip(el, caseDef, state, runResult) {
    const n = Number(state.n ?? runResult.input ?? 0);
    const curI = typeof state.i === 'number' ? state.i : -1;
    const total = state.tong ?? state.dem ?? 0;
    const show = Math.min(Math.max(n, curI), 10);
    const boxes = [];
    for (let k = 1; k <= show; k++) {
      const x = 18 + (k - 1) * 32;
      const isCur = k === curI;
      let match = false;
      if (caseDef.id === 'PY02') match = k <= curI;
      else if (caseDef.id === 'PY03') match = k % 2 === 0;
      else if (caseDef.id === 'PY10') match = k >= 5;
      const fill = isCur ? '#f7c57c' : match ? '#265c59' : '#18343f';
      boxes.push(`<rect x="${x}" y="52" width="28" height="36" rx="7" fill="${fill}" stroke="${isCur ? '#fff2d6' : match ? '#8ce8d0' : '#436972'}" stroke-width="${isCur ? 2.5 : 1.2}"/>`);
      boxes.push(`<text x="${x + 14}" y="75" text-anchor="middle" font-size="13" font-weight="800" fill="${isCur ? '#142d36' : '#e6faf4'}">${k}</text>`);
    }
    el.dataset.vizId = caseDef.id + ':strip';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Dải số vòng lặp">
      <rect x="10" y="14" width="340" height="148" rx="14" fill="#10252e" stroke="#36626c"/>
      <text x="20" y="38" font-size="12" font-weight="800" fill="#b4dcd7">Dải số 1..${n}${n > 10 ? ' (hiển thị 10 số đầu)' : ''}</text>
      ${boxes.join('') || '<text x="180" y="76" text-anchor="middle" font-size="13" fill="#9bc5c2">n = 0 (không có số nào)</text>'}
      <text x="20" y="122" font-size="14" font-weight="800" fill="#8ce8d0">${caseDef.id === 'PY02' ? 'tong' : 'dem'} = ${total}</text>
      <text x="20" y="146" font-size="12" fill="#e6faf4">Con trỏ i = ${curI >= 0 ? curI : '—'} · Mong đợi cuối: ${runResult.expected}</text>
    </svg>`;
  }

  function renderStringTape(el, state, runResult) {
    const s = String(state.s ?? runResult.input ?? '');
    const curChar = state.c;
    const dem = Number(state.dem ?? 0);
    const chars = [...s].slice(0, 11);
    const cells = chars.map((ch, idx) => {
      const x = 18 + idx * 30;
      const isA = ch === 'a' || ch === 'A';
      const fill = isA ? '#533a75' : '#1b3842';
      return `<rect x="${x}" y="52" width="26" height="38" rx="6" fill="${fill}" stroke="${isA ? '#e0b8ff' : '#4a7079'}"/>` +
        `<text x="${x + 13}" y="76" text-anchor="middle" font-size="14" font-weight="800" fill="#f5f8fa">${esc(ch === ' ' ? '␣' : ch)}</text>`;
    });
    el.dataset.vizId = 'tape';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Băng ký tự xâu s">
      <rect x="10" y="14" width="340" height="148" rx="14" fill="#10252e" stroke="#36626c"/>
      <text x="20" y="38" font-size="12" font-weight="800" fill="#b4dcd7">Băng ký tự s = "${esc(s)}"</text>
      ${cells.join('')}
      <text x="20" y="122" font-size="14" font-weight="800" fill="#e0b8ff">Ký tự đang xét c = ${curChar !== undefined ? '"' + esc(curChar) + '"' : '—'}</text>
      <text x="20" y="146" font-size="12" fill="#e6faf4">Đã đếm: ${dem} · Mong đợi: ${runResult.expected}</text>
    </svg>`;
  }

  function renderCandyMod(el, state, runResult) {
    const a = Number(state.a ?? (Array.isArray(runResult.input) ? runResult.input[0] : 0));
    const b = Math.max(1, Number(state.b ?? (Array.isArray(runResult.input) ? runResult.input[1] : 1)));
    const du = state.du;
    const q = Math.floor(a / b);
    const rem = a % b;
    el.dataset.vizId = 'candymod';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Chia kẹo lấy dư">
      <rect x="10" y="14" width="340" height="148" rx="14" fill="#10252e" stroke="#36626c"/>
      <text x="22" y="40" font-size="13" font-weight="800" fill="#b4dcd7">Chia đều ${a} viên kẹo cho ${b} bạn:</text>
      <rect x="22" y="56" width="150" height="58" rx="10" fill="#193d47" stroke="#6aaea9"/>
      <text x="97" y="76" text-anchor="middle" font-size="11" fill="#b4dcd7">MỖI BẠN ĐƯỢC (//)</text>
      <text x="97" y="103" text-anchor="middle" font-size="24" font-weight="800" fill="#8ce8d0">${q} viên</text>
      <rect x="188" y="56" width="150" height="58" rx="10" fill="#3a2c1e" stroke="#f7c57c"/>
      <text x="263" y="76" text-anchor="middle" font-size="11" fill="#ffe1b0">CÒN DƯ (%)</text>
      <text x="263" y="103" text-anchor="middle" font-size="24" font-weight="800" fill="#f7c57c">${rem} viên</text>
      <text x="22" y="144" font-size="13" font-weight="800" fill="#e6faf4">Biến du hiện tính = ${du !== undefined ? du : '—'} · Mong đợi: ${runResult.expected}</text>
    </svg>`;
  }

  function renderRectPerimeter(el, state, runResult) {
    const a = Number(state.a ?? (Array.isArray(runResult.input) ? runResult.input[0] : 3));
    const b = Number(state.b ?? (Array.isArray(runResult.input) ? runResult.input[1] : 5));
    const cv = state.cv;
    const ratio = a / Math.max(1, b);
    const rw = Math.round(Math.max(74, Math.min(168, 110 * Math.sqrt(ratio))));
    const rh = Math.round(Math.max(52, Math.min(92, 110 / Math.sqrt(ratio))));
    const rx = 110 - rw / 2;
    const ry = 88 - rh / 2;
    el.dataset.vizId = 'rect';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Hình chữ nhật tính chu vi">
      <rect x="10" y="14" width="340" height="148" rx="14" fill="#10252e" stroke="#36626c"/>
      <rect x="${rx}" y="${ry}" width="${rw}" height="${rh}" rx="6" fill="#234e62" stroke="#f7c57c" stroke-width="3"/>
      <text x="${rx + rw / 2}" y="${ry - 6}" text-anchor="middle" font-size="13" font-weight="800" fill="#f7c57c">a = ${a}</text>
      <text x="${rx + rw + 18}" y="${ry + rh / 2 + 5}" font-size="13" font-weight="800" fill="#8ce8d0">b = ${b}</text>
      <text x="230" y="72" font-size="12" fill="#b4dcd7" font-weight="800">CHU VI (cv)</text>
      <text x="230" y="106" font-size="30" fill="#8ce8d0" font-weight="800">${cv !== undefined ? cv : '—'}</text>
      <text x="230" y="134" font-size="12" fill="#e6faf4">Mong đợi: ${runResult.expected}</text>
    </svg>`;
  }

  function renderCompareBars(el, state, runResult) {
    const a = Number(state.a ?? (Array.isArray(runResult.input) ? runResult.input[0] : 0));
    const b = Number(state.b ?? (Array.isArray(runResult.input) ? runResult.input[1] : 0));
    const maxA = Math.max(1, Math.abs(a), Math.abs(b));
    const ha = Math.max(18, Math.round((Math.abs(a) / maxA) * 72));
    const hb = Math.max(18, Math.round((Math.abs(b) / maxA) * 72));
    el.dataset.vizId = 'compare';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="So sánh hai số a và b">
      <rect x="10" y="14" width="340" height="148" rx="14" fill="#10252e" stroke="#36626c"/>
      <rect x="74" y="${124 - ha}" width="64" height="${ha}" rx="8" fill="${a >= b ? '#8ce8d0' : '#4a7a88'}"/>
      <text x="106" y="${116 - ha}" text-anchor="middle" font-size="16" font-weight="800" fill="#e6faf4">a = ${a}</text>
      <rect x="218" y="${124 - hb}" width="64" height="${hb}" rx="8" fill="${b >= a ? '#8ce8d0' : '#4a7a88'}"/>
      <text x="250" y="${116 - hb}" text-anchor="middle" font-size="16" font-weight="800" fill="#e6faf4">b = ${b}</text>
      <text x="180" y="150" text-anchor="middle" font-size="12" font-weight="800" fill="#f7c57c">Số lớn hơn cần in: ${runResult.expected}</text>
    </svg>`;
  }

  function renderClockConvert(el, state, runResult) {
    const n = Number(state.n ?? runResult.input ?? 0);
    const giay = state.giay;
    el.dataset.vizId = 'clockconv';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Đổi phút sang giây">
      <rect x="10" y="14" width="340" height="148" rx="14" fill="#10252e" stroke="#36626c"/>
      <rect x="26" y="44" width="114" height="72" rx="12" fill="#1a414c" stroke="#7ab3b3"/>
      <text x="83" y="68" text-anchor="middle" font-size="11" fill="#b4dcd7" font-weight="800">SỐ PHÚT (n)</text>
      <text x="83" y="102" text-anchor="middle" font-size="28" font-weight="800" fill="#f7c57c">${n}</text>
      <text x="180" y="86" text-anchor="middle" font-size="18" font-weight="800" fill="#8ce8d0">→ ×60 →</text>
      <rect x="220" y="44" width="114" height="72" rx="12" fill="#1a414c" stroke="#8ce8d0"/>
      <text x="277" y="68" text-anchor="middle" font-size="11" fill="#b4dcd7" font-weight="800">SỐ GIÂY</text>
      <text x="277" y="102" text-anchor="middle" font-size="26" font-weight="800" fill="#8ce8d0">${giay !== undefined ? giay : '—'}</text>
      <text x="180" y="146" text-anchor="middle" font-size="12" fill="#e6faf4">Mong đợi: ${runResult.expected} giây</text>
    </svg>`;
  }

  function renderDigitsSplit(el, state, runResult) {
    const n = Number(state.n ?? runResult.input ?? 0);
    const chuc = state.chuc;
    const donvi = state.donvi;
    el.dataset.vizId = 'digits';
    el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Tách chữ số hàng chục và đơn vị">
      <rect x="10" y="14" width="340" height="148" rx="14" fill="#10252e" stroke="#36626c"/>
      <text x="180" y="40" text-anchor="middle" font-size="14" font-weight="800" fill="#f7c57c">Số hai chữ số: n = ${n}</text>
      <rect x="44" y="54" width="104" height="68" rx="12" fill="#1d4452" stroke="#8ec4ed" stroke-width="2"/>
      <text x="96" y="75" text-anchor="middle" font-size="11" fill="#b8d9f4" font-weight="800">HÀNG CHỤC</text>
      <text x="96" y="108" text-anchor="middle" font-size="28" font-weight="800" fill="#e6faf4">${chuc !== undefined ? chuc : '?'}</text>
      <text x="180" y="96" text-anchor="middle" font-size="26" font-weight="800" fill="#f7c57c">+</text>
      <rect x="212" y="54" width="104" height="68" rx="12" fill="#1d4452" stroke="#8ce8d0" stroke-width="2"/>
      <text x="264" y="75" text-anchor="middle" font-size="11" fill="#b4dcd7" font-weight="800">HÀNG ĐƠN VỊ</text>
      <text x="264" y="108" text-anchor="middle" font-size="28" font-weight="800" fill="#e6faf4">${donvi !== undefined ? donvi : '?'}</text>
      <text x="180" y="148" text-anchor="middle" font-size="12" fill="#e6faf4">Tổng mong đợi: ${runResult.expected}</text>
    </svg>`;
  }

  function renderBars(el, state, runResult) {
    const entries = Object.entries(state).filter(([, v]) => typeof v === 'number').slice(0, 5);
    const keys = entries.map(([k]) => k).join('|');
    if (!entries.length) {
      el.dataset.vizId = '';
      el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Chờ dữ liệu chạy">
        <path d="M16 88H74l14-28 24 56 16-28h216" fill="none" stroke="#80c3bb" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
        <text x="180" y="136" text-anchor="middle" font-size="13" fill="#b4dcd7">Bấm Chạy hoặc Tiếp để quan sát dữ liệu</text>
      </svg>`;
      return;
    }
    const max = Math.max(
      1,
      ...runResult.trace.flatMap((f) => Object.values(f.state || {}).filter((v) => typeof v === 'number').map(Math.abs))
    );
    if (el.dataset.vizId !== 'bars:' + keys + ':' + max) {
      el.dataset.vizId = 'bars:' + keys + ':' + max;
      el.innerHTML = `<svg viewBox="0 0 360 176" role="img" aria-label="Biểu đồ độ lớn các biến">
        ${entries
          .map(([k], i) => {
            const y = 20 + i * 28;
            return `<text x="14" y="${y + 13}" font-size="13" font-weight="800" fill="#e6faf4">${esc(k)}</text>
              <rect x="96" y="${y}" width="186" height="16" rx="5" fill="#23424d"/>
              <rect class="bar" x="96" y="${y}" width="186" height="16" rx="5" fill="#8ce8d0"/>
              <text class="bar-value" x="292" y="${y + 13}" font-size="13" font-weight="800" fill="#f7c57c"></text>`;
          })
          .join('')}
        <text x="14" y="166" font-size="11" fill="#a8d0cb">Thang nhất quán 0–${max} · số âm tô màu cam</text>
      </svg>`;
    }
    const bars = el.querySelectorAll('.bar');
    const vals = el.querySelectorAll('.bar-value');
    entries.forEach(([, v], i) => {
      bars[i].setAttribute('fill', v < 0 ? '#f4b17b' : '#8ce8d0');
      bars[i].style.transform = `scaleX(${Math.max(0.02, Math.abs(v) / max)})`;
      vals[i].textContent = String(v);
    });
  }

  global.ThtLab = global.ThtLab || {};
  global.ThtLab.Visualizers = { render };
})(typeof window !== 'undefined' ? window : globalThis);
