/* Màn chào: máy chiếu gõ mã Python + câu tôn sư trọng đạo đổi sau ~20 giây. Chạy hoàn toàn offline. */
(function () {
  'use strict';

  var SNIPPETS = [
    { code: 'n = int(input())\ntong = 0\nfor i in range(1, n + 1):\n    tong = tong + i\nprint(tong)', out: 'Nhập 5  →  15' },
    { code: 'a = int(input())\nb = int(input())\nif a > b:\n    print(a)\nelse:\n    print(b)', out: 'Nhập 7, 9  →  9' },
    { code: 'dem = 0\nfor so in range(1, 101):\n    if so % 3 == 0:\n        dem = dem + 1\nprint(dem)', out: 'Kết quả  →  33' },
    { code: 'n = int(input())\nwhile n > 0:\n    print(n % 10)\n    n = n // 10', out: 'Nhập 368  →  8 6 3' },
    { code: 'ten = input()\nprint("Chào bạn", ten)\nprint("Cùng học Python nhé!")', out: 'Nhập An  →  Chào bạn An' },
    { code: 's = 0\nfor x in [3, 8, 2, 7]:\n    if x % 2 == 1:\n        s = s + x\nprint(s)', out: 'Kết quả  →  10' }
  ];

  var QUOTES = [
    ['Không thầy đố mày làm nên.', 'Tục ngữ'],
    ['Muốn sang thì bắc cầu Kiều, muốn con hay chữ thì yêu lấy thầy.', 'Ca dao'],
    ['Nhất tự vi sư, bán tự vi sư.', 'Châm ngôn'],
    ['Một chữ cũng là thầy, nửa chữ cũng là thầy.', 'Tục ngữ'],
    ['Tiên học lễ, hậu học văn.', 'Châm ngôn'],
    ['Uống nước nhớ nguồn.', 'Tục ngữ'],
    ['Ăn quả nhớ kẻ trồng cây.', 'Tục ngữ'],
    ['Học, học nữa, học mãi.', 'V. I. Lê-nin'],
    ['Vì lợi ích mười năm thì phải trồng cây, vì lợi ích trăm năm thì phải trồng người.', 'Chủ tịch Hồ Chí Minh'],
    ['Non sông Việt Nam có trở nên tươi đẹp hay không, dân tộc Việt Nam có bước tới đài vinh quang để sánh vai với các cường quốc năm châu được hay không, chính là nhờ một phần lớn ở công học tập của các em.', 'Chủ tịch Hồ Chí Minh, Thư gửi học sinh (1945)'],
    ['Không có việc gì khó, chỉ sợ lòng không bền; đào núi và lấp biển, quyết chí ắt làm nên.', 'Chủ tịch Hồ Chí Minh'],
    ['Hiền tài là nguyên khí của quốc gia.', 'Thân Nhân Trung'],
    ['Học thầy không tày học bạn.', 'Tục ngữ'],
    ['Có công mài sắt, có ngày nên kim.', 'Tục ngữ'],
    ['Mồng một Tết cha, mồng hai Tết mẹ, mồng ba Tết thầy.', 'Tục ngữ'],
    ['Kính thầy mới được làm thầy.', 'Tục ngữ'],
    ['Cơm cha, áo mẹ, chữ thầy; gắng công mà học có ngày thành danh.', 'Ca dao'],
    ['Ngọc không mài không sáng, người không học không biết đạo.', 'Châm ngôn'],
    ['Người không học như ngọc không mài.', 'Châm ngôn'],
    ['Học ăn, học nói, học gói, học mở.', 'Tục ngữ'],
    ['Đi một ngày đàng, học một sàng khôn.', 'Tục ngữ'],
    ['Muốn biết phải hỏi, muốn giỏi phải học.', 'Tục ngữ'],
    ['Dốt đến đâu học lâu cũng biết.', 'Tục ngữ'],
    ['Gần mực thì đen, gần đèn thì rạng.', 'Tục ngữ'],
    ['Một kho vàng không bằng một nang chữ.', 'Tục ngữ'],
    ['Ăn vóc, học hay.', 'Thành ngữ'],
    ['Học một biết mười.', 'Thành ngữ']
  ];

  var QUOTE_MS = 20000;
  var reduce = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };

  function esc(t) { return t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  var KW = { 'for': 1, 'in': 1, 'if': 1, 'else': 1, 'elif': 1, 'while': 1, 'and': 1, 'or': 1, 'not': 1 };
  var FN = { 'print': 1, 'input': 1, 'int': 1, 'range': 1, 'map': 1, 'len': 1, 'max': 1 };
  // Tô màu một dòng mã (chỉ dùng cho các đoạn mẫu ở trên)
  function hl(line) {
    var out = '', re = /("[^"]*"?)|(\b\d+\b)|([A-Za-z_]\w*)|(\s+)|(.)/g, m;
    while ((m = re.exec(line))) {
      if (m[1]) out += '<span class="sy-s">' + esc(m[1]) + '</span>';
      else if (m[2]) out += '<span class="sy-n">' + m[2] + '</span>';
      else if (m[3]) out += KW[m[3]] ? '<span class="sy-k">' + m[3] + '</span>' : FN[m[3]] ? '<span class="sy-f">' + m[3] + '</span>' : esc(m[3]);
      else if (m[4]) out += m[4];
      else out += '<span class="sy-o">' + esc(m[5]) + '</span>';
    }
    return out;
  }
  function render(el, text, out, done) {
    var lines = text.split('\n');
    var html = lines.map(function (l, i) { return '<span class="ln">' + (i + 1) + '</span>' + hl(l); }).join('\n');
    if (!done) html += '<span class="ws-caret"></span>';
    else if (out) html += '\n<span class="ws-out">' + esc(out) + '</span><span class="ws-caret"></span>';
    el.innerHTML = html;
  }
  function welcomeVisible() {
    var w = document.getElementById('welcomeScreen');
    return w && !w.classList.contains('hidden') && w.offsetParent !== null && !document.hidden;
  }

  function startTyping() {
    var el = document.getElementById('wsCode');
    if (!el) return;
    var idx = Math.floor(Math.random() * SNIPPETS.length);
    if (reduce.matches) { render(el, SNIPPETS[idx].code, SNIPPETS[idx].out, true); return; }
    var pos = 0, phase = 'type';
    function tick() {
      var sn = SNIPPETS[idx], delay = 70;
      if (!welcomeVisible() || el.offsetParent === null) { setTimeout(tick, 800); return; }
      if (phase === 'type') {
        pos++;
        render(el, sn.code.slice(0, pos), '', false);
        var ch = sn.code.charAt(pos - 1);
        delay = ch === '\n' ? 380 : ch === ' ' ? 45 : 60 + Math.random() * 70;
        if (pos >= sn.code.length) { phase = 'show'; delay = 500; }
      } else if (phase === 'show') {
        render(el, sn.code, sn.out, true);
        phase = 'clear'; delay = 3200;
      } else {
        idx = (idx + 1) % SNIPPETS.length; pos = 0; phase = 'type';
        render(el, '', '', false); delay = 450;
      }
      setTimeout(tick, delay);
    }
    tick();
  }

  function startQuotes() {
    var box = document.getElementById('wqBody'), tx = document.getElementById('wqText'), src = document.getElementById('wqSrc');
    if (!box || !tx || !src) return;
    var order = QUOTES.map(function (_, i) { return i; });
    for (var i = order.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = order[i]; order[i] = order[j]; order[j] = t; }
    var k = 0;
    function show(n) {
      var q = QUOTES[order[n % order.length]];
      tx.textContent = q[0];
      src.textContent = q[1];
    }
    show(k);
    setInterval(function () {
      k++;
      if (reduce.matches) { show(k); return; }
      box.classList.add('fade');
      setTimeout(function () { show(k); box.classList.remove('fade'); }, 650);
    }, QUOTE_MS);
  }

  window.THT_HERO = { quotes: QUOTES, snippets: SNIPPETS, quoteMs: QUOTE_MS };
  // Đặt cảnh động vào đúng chỗ theo kích thước: top / box / flow (xem css .w-scene.mode-*)
  function placeScene() {
    var sc = document.querySelector('.w-scene'), inner = document.querySelector('.w-inner');
    if (!sc || !inner) return;
    var w = window.innerWidth, h = window.innerHeight, land = w > h;
    var mode = w >= 1061 ? ((land && h >= 880) ? 'top' : 'box') : (!land && w >= 700 ? 'ptop' : 'flow');
    if (sc.getAttribute('data-mode') === mode) return;
    sc.setAttribute('data-mode', mode);
    sc.classList.remove('mode-top', 'mode-box', 'mode-flow', 'mode-ptop');
    sc.classList.add('mode-' + mode);
    var grid = inner.querySelector('.w-grid'), box = inner.querySelector('.w-hero-box');
    if (box) box.classList.toggle('has-scene', mode === 'box');
    if (mode === 'top' || mode === 'ptop') inner.insertBefore(sc, grid);
    else if (mode === 'box' && box) box.insertBefore(sc, box.querySelector('.w-stats'));
    else if (grid && grid.firstElementChild) grid.insertBefore(sc, grid.firstElementChild.nextSibling);
  }
  var rzT = 0;
  window.addEventListener('resize', function () { clearTimeout(rzT); rzT = setTimeout(placeScene, 120); });
  window.addEventListener('orientationchange', function () { setTimeout(placeScene, 200); });
  function init() { placeScene(); startTyping(); startQuotes(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
