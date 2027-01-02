/*
 * Xưởng Gỡ Lỗi — Điều phối giao diện Giai đoạn 1 (Visual+ Signal · Motion UI 12.2).
 * Tách biệt hoàn toàn khỏi lõi thực thi (PythonVM, ScratchVM), dữ liệu (Cases) và bộ kiểm (Verifier).
 */
(function () {
  'use strict';

  const { Cases, Verifier, ScratchVM, Covers, Visualizers } = window.ThtLab;
  const $ = (s) => document.querySelector(s);
  const all = (s) => [...document.querySelectorAll(s)];
  const root = document.documentElement;

  const store = {
    get(k, fallback) {
      try {
        const raw = localStorage.getItem('thtlab-v1:' + k);
        return raw === null ? fallback : JSON.parse(raw);
      } catch {
        return fallback;
      }
    },
    set(k, v) {
      try {
        localStorage.setItem('thtlab-v1:' + k, JSON.stringify(v));
      } catch {
        // Ignore storage quota errors in private mode
      }
    }
  };

  const esc = (s) =>
    String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const fmt = (v) => (Array.isArray(v) ? v.join(' · ') : String(v));
  const icon = (name) => `<svg aria-hidden="true"><use href="#i-${name}"/></svg>`;

  /* Trạng thái ứng dụng */
  let progress = store.get('solved', {});
  let notes = store.get('notes', {});
  let theme = store.get('theme', 'petrol');
  let mode = store.get('mode', 'auto');
  let manualReduce = Boolean(store.get('reduce', false));

  let kind = 'all';
  let page = 0;
  let catalogY = 0;
  let lastCard = '';

  let caseId = 'SC01';
  let currentProgram = null; // string (Python) hoặc blocks AST (Scratch)
  let selectedBlockId = null; // khối Scratch đang được chọn làm đích thay thế
  let suspectPickedLine = -1; // dòng/khối HS chọn nghi sai
  let predictedDone = false;
  let locatedDone = false;
  let editedDone = false;

  let fixture = 0;
  let customRunActive = false;
  let runResult = null;
  let stepIdx = 0;
  let timer = null;
  let playing = false;
  let hintTier = 0;
  let verifySummary = null;
  let previousVars = {};
  let draggingPaletteIdx = -1;

  const mediaReduce = matchMedia('(prefers-reduced-motion: reduce)');
  const mediaDark = matchMedia('(prefers-color-scheme: dark)');

  if (!['petrol', 'fern', 'copper'].includes(theme)) theme = 'petrol';
  if (!['auto', 'light', 'dark'].includes(mode)) mode = 'auto';

  function applyAppearance() {
    root.dataset.theme = theme;
    root.dataset.mode = mode === 'auto' ? (mediaDark.matches ? 'dark' : 'light') : mode;
    const isReduced = manualReduce || mediaReduce.matches;
    root.dataset.reduce = isReduced ? 'yes' : 'no';

    const modeLabels = { auto: 'Giao diện tự động', light: 'Giao diện sáng', dark: 'Giao diện tối' };
    $('#mode').setAttribute('aria-label', modeLabels[mode]);
    $('#mode').title = modeLabels[mode];

    all('[data-theme-choice]').forEach((b) =>
      b.setAttribute('aria-pressed', String(b.dataset.themeChoice === theme))
    );
    $('#reduce').setAttribute('aria-pressed', String(manualReduce));
    $('#reduceState').textContent = manualReduce ? 'Bật' : 'Tắt';
  }

  applyAppearance();

  /* Header controls: chủ đề, sáng/tối/tự động, giảm chuyển động */
  $('#palette').addEventListener('click', () => {
    const willOpen = $('#settings').hidden;
    $('#settings').hidden = !willOpen;
    $('#palette').setAttribute('aria-expanded', String(willOpen));
  });

  all('[data-theme-choice]').forEach((btn) => {
    btn.addEventListener('click', () => {
      theme = btn.dataset.themeChoice;
      store.set('theme', theme);
      applyAppearance();
    });
  });

  $('#mode').addEventListener('click', () => {
    const order = ['auto', 'light', 'dark'];
    mode = order[(order.indexOf(mode) + 1) % order.length];
    store.set('mode', mode);
    applyAppearance();
    if (root.dataset.reduce !== 'yes') {
      $('#mode').classList.add('spin');
      setTimeout(() => $('#mode').classList.remove('spin'), 380);
    }
  });

  $('#reduce').addEventListener('click', () => {
    manualReduce = !manualReduce;
    store.set('reduce', manualReduce);
    applyAppearance();
  });

  mediaReduce.addEventListener('change', applyAppearance);
  mediaDark.addEventListener('change', applyAppearance);

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      if (!$('#settings').hidden) {
        $('#settings').hidden = true;
        $('#palette').setAttribute('aria-expanded', 'false');
        $('#palette').focus();
      } else if (playing) {
        stopPlayback();
      }
    }
  });

  document.addEventListener('click', (e) => {
    if (!$('#settings').hidden && !$('#settings').contains(e.target) && !$('#palette').contains(e.target)) {
      $('#settings').hidden = true;
      $('#palette').setAttribute('aria-expanded', 'false');
    }
  });

  /* Thanh tiến độ cuộn & nút về đầu trang */
  function onScroll() {
    const maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    const ratio = Math.min(1, Math.max(0, window.scrollY / maxScroll));
    $('#scrollBar').style.transform = `scaleX(${ratio})`;
    $('#toTop').hidden = window.scrollY < 520;
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  $('#toTop').addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: root.dataset.reduce === 'yes' ? 'instant' : 'smooth' });
  });

  /* Ripple chạm cho nút chính màn chào */
  function attachRipple(btn) {
    btn.addEventListener('pointerdown', (e) => {
      if (root.dataset.reduce === 'yes') return;
      const rect = btn.getBoundingClientRect();
      const size = Math.max(rect.width, rect.height);
      const wave = document.createElement('span');
      wave.className = 'ripple';
      wave.style.width = wave.style.height = size + 'px';
      wave.style.left = e.clientX - rect.left - size / 2 + 'px';
      wave.style.top = e.clientY - rect.top - size / 2 + 'px';
      btn.appendChild(wave);
      setTimeout(() => wave.remove(), 580);
    });
  }
  attachRipple($('#enter'));

  /* Khởi tạo ma trận hạt trạng thái biến hình (Orb) */
  (function buildOrbParticles() {
    const dots = [];
    for (let y = 0; y < 7; y++) {
      for (let x = 0; x < 7; x++) {
        if ((x - 3) ** 2 + (y - 3) ** 2 > 11) continue;
        const r = (2.7 + ((x + y) % 3) * 0.4).toFixed(1);
        const delay = ((x + y) * 0.06).toFixed(2);
        dots.push(`<circle cx="${17 + x * 11}" cy="${17 + y * 11}" r="${r}" style="--j:${delay}s"/>`);
      }
    }
    $('#orbDots').innerHTML = dots.join('');
  })();

  function setStatus(state, text, sub) {
    $('#status').dataset.state = state;
    $('#statusText').textContent = text;
    $('#statusSub').textContent = sub;
  }

  function currentCase() {
    return Verifier.getCaseById(caseId);
  }

  function updateProgressChip() {
    const solvedCount = Cases.filter((c) => progress[c.id] === true).length;
    $('#doneCount').textContent = `${solvedCount}/${Cases.length}`;
    $('#doneBar').style.transform = `scaleX(${Cases.length ? solvedCount / Cases.length : 0})`;
  }

  /* =====================================================================
     MÀN 2: KHO BÀI — 10 bài/trang (4-4-2 kho riêng; 5+5 = 2-2-1 mục Tất cả)
     ===================================================================== */
  const LEVELS = ['Dễ', 'Trung bình', 'Nâng cao'];
  const LEVEL_KEYS = ['easy', 'medium', 'hard'];
  const LEVEL_SUBS = ['Khởi động quan sát', 'Tìm quy luật lỗi', 'Thử thách kỹ sư'];
  const GROUPS = ['all', 'Scratch', 'Python'];

  function buildPages(selectedKind) {
    const quota = selectedKind === 'all' ? [2, 2, 1] : [4, 4, 2];
    const langs = selectedKind === 'all' ? ['Scratch', 'Python'] : [selectedKind];
    const pageCount = Math.max(
      1,
      ...langs.flatMap((lang) =>
        LEVELS.map((lv, j) => Math.ceil(Cases.filter((c) => c.kind === lang && c.level === lv).length / quota[j]))
      )
    );
    return Array.from({ length: pageCount }, (_, p) =>
      LEVELS.map((lv, j) => {
        const lists = langs.map((lang) =>
          Cases.filter((c) => c.kind === lang && c.level === lv).slice(p * quota[j], (p + 1) * quota[j])
        );
        const out = [];
        for (let i = 0; i < quota[j]; i++) {
          lists.forEach((list) => {
            if (list[i]) out.push(list[i]);
          });
        }
        return out;
      })
    );
  }

  function renderCatalog(direction = 0) {
    const pages = buildPages(kind);
    page = Math.min(Math.max(0, page), pages.length - 1);
    const rows = pages[page];
    const items = rows.flat();

    const countOf = (k) => (k === 'all' ? Cases.length : Cases.filter((c) => c.kind === k).length);
    GROUPS.forEach((k) => {
      $('#count-' + k).textContent = countOf(k) + ' bài';
    });
    all('[data-lcount]').forEach((el) => {
      el.textContent = countOf(el.dataset.lcount) + ' hồ sơ';
    });

    const rail = $('#kindFilter');
    rail.style.setProperty('--index', GROUPS.indexOf(kind));
    all('[data-kind]').forEach((btn) => btn.setAttribute('aria-pressed', String(btn.dataset.kind === kind)));

    const scCount = items.filter((c) => c.kind === 'Scratch').length;
    const pyCount = items.filter((c) => c.kind === 'Python').length;
    $('#mixInfo').textContent =
      kind === 'all'
        ? `Trang ${page + 1}: ${scCount} Scratch · ${pyCount} Python  |  Mỗi kho 2 Dễ · 2 Trung bình · 1 Nâng cao`
        : `Kho ${kind}: ${rows[0].length} Dễ · ${rows[1].length} Trung bình · ${rows[2].length} Nâng cao`;

    let enterIndex = 0;
    $('#caseGrid').innerHTML = rows
      .map(
        (row, j) => `<section class="catalog-row ${LEVEL_KEYS[j]}" data-level="${LEVELS[j]}">
          <div class="row-head">
            <span class="row-index">0${j + 1}</span>
            <div>
              <h2>${LEVELS[j]}</h2>
              <small>${LEVEL_SUBS[j]}</small>
            </div>
            <span class="row-count">${row.length} hồ sơ</span>
          </div>
          <div class="card-grid">
            ${row
              .map((c) => {
                const isDone = progress[c.id] === true;
                const langIcon = c.kind === 'Scratch' ? 'blocks' : 'code';
                return `<button type="button" class="case-tile" data-case="${c.id}" data-kind-card="${c.kind}" style="--enter:${enterIndex++}" aria-label="${esc(c.id + ' ' + c.title + ' · ' + c.kind + ' · ' + c.level + (isDone ? ' · Đã kiểm chứng' : ''))}">
                  <div class="tile-cover">
                    <span class="tile-id">${c.id}</span>
                    <span class="tile-language">${icon(langIcon)}${c.kind}</span>
                    ${Covers.art(c.id)}
                  </div>
                  <div class="tile-content">
                    <h3>${esc(c.title)}</h3>
                    <div class="tile-bottom">
                      <span>${c.level}</span>
                      <b class="tile-status ${isDone ? 'done' : ''}">${isDone ? icon('check') + 'Đã kiểm chứng' : 'Tìm lỗi'}</b>
                    </div>
                  </div>
                </button>`;
              })
              .join('')}
          </div>
        </section>`
      )
      .join('');

    const grid = $('#caseGrid');
    grid.classList.remove('grid-slide');
    void grid.offsetWidth;
    if (direction) {
      grid.style.setProperty('--slide', direction > 0 ? '24px' : '-24px');
      grid.classList.add('grid-slide');
    }

    all('[data-case]').forEach((btn) => {
      btn.addEventListener('click', () => {
        catalogY = window.scrollY;
        lastCard = btn.dataset.case;
        openCase(btn.dataset.case);
      });
    });

    $('#pageInfo').textContent = `Trang ${page + 1}/${pages.length}`;
    $('#pageRange').textContent = `${items.length} bài trên trang · Tổng ${countOf(kind)} hồ sơ`;
    $('#pageNumbers').innerHTML = pages
      .map(
        (_, n) =>
          `<button type="button" data-page="${n}" ${n === page ? 'aria-current="page"' : ''}>${n + 1}</button>`
      )
      .join('');
    $('#pagePrevious').disabled = page === 0;
    $('#pageFollowing').disabled = page === pages.length - 1;

    all('[data-page]').forEach((btn) => btn.addEventListener('click', () => goPage(Number(btn.dataset.page))));
    updateProgressChip();
  }

  function goPage(nextPage) {
    const pages = buildPages(kind);
    if (nextPage === page || nextPage < 0 || nextPage >= pages.length) return;
    const dir = nextPage > page ? 1 : -1;
    page = nextPage;
    renderCatalog(dir);
    $('#caseGrid').scrollIntoView({ block: 'start', behavior: root.dataset.reduce === 'yes' ? 'instant' : 'smooth' });
  }

  $('#pagePrevious').addEventListener('click', () => goPage(page - 1));
  $('#pageFollowing').addEventListener('click', () => goPage(page + 1));

  all('[data-kind]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const nextKind = btn.dataset.kind;
      if (nextKind === kind) return;
      const dir = GROUPS.indexOf(nextKind) > GROUPS.indexOf(kind) ? 1 : -1;
      kind = nextKind;
      page = 0;
      renderCatalog(dir);
    });
  });

  function enterCatalog(initialKind = 'all') {
    stopPlayback();
    kind = initialKind;
    page = 0;
    catalogY = 0;
    $('#welcome').hidden = true;
    $('#lab').hidden = true;
    $('#catalogView').hidden = false;
    renderCatalog(1);
    window.scrollTo({ top: 0, behavior: 'instant' });
  }

  $('#enter').addEventListener('click', () => enterCatalog('all'));
  all('[data-start]').forEach((btn) => btn.addEventListener('click', () => enterCatalog(btn.dataset.start)));

  $('#home').addEventListener('click', () => {
    stopPlayback();
    $('#lab').hidden = true;
    $('#catalogView').hidden = true;
    $('#welcome').hidden = false;
    window.scrollTo({ top: 0, behavior: 'instant' });
  });

  /* =====================================================================
     MÀN 3: PHÒNG GỠ LỖI
     ===================================================================== */
  function openCase(nextId) {
    stopPlayback();
    $('#catalogView').hidden = true;
    $('#lab').hidden = false;
    loadCase(nextId);
    window.scrollTo({ top: 0, behavior: 'instant' });

    const pages = buildPages(kind);
    const list = pages[page].flat();
    $('#nextCase').disabled = list.findIndex((c) => c.id === caseId) === list.length - 1 && page === pages.length - 1;
  }

  $('#backCatalog').addEventListener('click', () => {
    stopPlayback();
    $('#lab').hidden = true;
    $('#catalogView').hidden = false;
    renderCatalog(0);
    requestAnimationFrame(() => {
      window.scrollTo({ top: catalogY, behavior: 'instant' });
      const card = $(`[data-case="${lastCard}"]`);
      if (card) card.focus({ preventScroll: true });
    });
  });

  $('#nextCase').addEventListener('click', () => {
    const pages = buildPages(kind);
    const list = pages[page].flat();
    const curIdx = list.findIndex((c) => c.id === caseId);
    let nextObj = list[curIdx + 1];
    if (!nextObj && page + 1 < pages.length) {
      page++;
      nextObj = pages[page].flat()[0];
      catalogY = 0;
    }
    if (nextObj) {
      lastCard = nextObj.id;
      openCase(nextObj.id);
    }
  });

  function updateStepBadges() {
    const steps = {
      predict: predictedDone,
      locate: locatedDone,
      edit: editedDone,
      verify: progress[caseId] === true
    };
    all('#labSteps li').forEach((li) => {
      li.classList.toggle('done', Boolean(steps[li.dataset.step]));
    });
  }

  function loadCase(nextId) {
    stopPlayback();
    caseId = nextId;
    const c = currentCase();
    currentProgram = Verifier.getStarterProgram(c);
    selectedBlockId = null;
    suspectPickedLine = -1;
    predictedDone = false;
    locatedDone = false;
    editedDone = false;
    fixture = 0;
    customRunActive = false;
    verifySummary = null;
    hintTier = 0;

    $('#benchName').textContent = `${c.id} · ${c.kind} · ${c.level}`;
    $('#caseId').textContent = c.id;
    $('#caseKindTag').innerHTML = `${icon(c.kind === 'Scratch' ? 'blocks' : 'code')}<span>${c.kind}</span>`;
    $('#level').textContent = c.level;
    $('#caseTitle').textContent = c.title;
    $('#caseDesc').textContent = c.desc;
    $('#goal').textContent = c.goal;
    $('#langTag').textContent = c.kind === 'Scratch' ? 'MÔ PHỎNG KHỐI SCRATCH' : 'PYTHON TIỂU HỌC';
    $('#editorNote').textContent =
      c.kind === 'Scratch'
        ? 'Bước 2: Chạm chọn khối nghi sai rồi kéo thả hoặc bấm linh kiện từ khay để thay thế.'
        : 'Bước 2: Bấm dòng nghi sai ở khung trên, sau đó sửa trực tiếp mã Python nhiều dòng bên dưới.';

    // Reset suspect banner
    $('#suspectBanner').className = 'suspect-banner';
    $('#suspectText').textContent = 'Bấm vào dòng hoặc khối em nghi đang gây lỗi để đánh dấu.';

    // Render Prediction panel
    renderPrediction(c);

    // Toggle Python vs Scratch workspaces
    $('#pythonWorkspace').hidden = c.kind !== 'Python';
    $('#scratchWorkspace').hidden = c.kind !== 'Scratch';

    if (c.kind === 'Python') {
      $('#pyTextarea').value = currentProgram;
      $('#pyError').hidden = true;
      renderPythonGuidedOptions(c);
    } else {
      renderScratchPalette(c);
    }

    // Hints
    $('#hintList').hidden = true;
    $('#hintList').innerHTML = '';
    $('#hintBtn').disabled = false;
    $('#hintBtnLabel').textContent = `Mở gợi ý (Tầng 1/${c.hints.length})`;

    // Custom input box
    $('#customHint').textContent = c.inputSpec.hint;
    $('#customLabel').textContent = c.inputSpec.label;
    $('#customInput').placeholder = c.inputSpec.placeholder;
    $('#customInput').value = '';
    $('#customFeedback').hidden = true;

    // Reason & Explain box
    $('#explainText').textContent = c.why;
    $('#reasonBox').hidden = true;
    $('#counterexampleBox').hidden = true;
    $('#studentNote').value = notes[c.id] || '';
    renderReasonChoices(c);

    updateStepBadges();
    executeCurrent(true);

    const bench = $('.bench');
    bench.classList.remove('arrive');
    void bench.offsetWidth;
    bench.classList.add('arrive');
  }

  /* Bước 1: Dự đoán trước khi chạy */
  function renderPrediction(c) {
    $('#predictBody').hidden = false;
    $('#togglePredict').setAttribute('aria-expanded', 'true');
    $('#togglePredict').textContent = 'Thu gọn';
    $('#predictQuestion').textContent = c.prediction.question;
    $('#predictFeedback').hidden = true;

    $('#predictChoices').innerHTML = c.prediction.choices
      .map((label, idx) => `<button type="button" data-pred="${idx}">${esc(label)}</button>`)
      .join('');

    all('[data-pred]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const picked = Number(btn.dataset.pred);
        predictedDone = true;
        updateStepBadges();
        all('[data-pred]').forEach((b) => {
          const idx = Number(b.dataset.pred);
          b.dataset.picked = String(idx === picked);
          b.dataset.correct = String(idx === c.prediction.correctChoice);
        });
        const isRight = picked === c.prediction.correctChoice;
        $('#predictFeedback').hidden = false;
        $('#predictFeedback').textContent =
          (isRight ? 'Dự đoán rất chuẩn! ' : 'Thú vị đấy! Bấm Chạy để kiểm tra ngay: ') + c.prediction.explain;
      });
    });
  }

  $('#togglePredict').addEventListener('click', () => {
    const willHide = !$('#predictBody').hidden;
    $('#predictBody').hidden = willHide;
    $('#togglePredict').setAttribute('aria-expanded', String(!willHide));
    $('#togglePredict').textContent = willHide ? 'Mở dự đoán' : 'Thu gọn';
  });

  /* Bước 2: Đánh dấu dòng/khối nghi sai */
  function pickSuspect(lineIdx, blockId = null) {
    const c = currentCase();
    suspectPickedLine = lineIdx;
    if (blockId) selectedBlockId = blockId;

    const isRightLine = c.kind === 'Python' ? lineIdx === c.suspectLine : blockId === c.suspectBlockId;
    if (isRightLine) {
      locatedDone = true;
      updateStepBadges();
      $('#suspectBanner').className = 'suspect-banner found';
      $('#suspectText').textContent =
        c.kind === 'Scratch'
          ? `Chính xác! Khối #${lineIdx + 1} chính là chỗ cần kiểm tra. ${c.lineNote}`
          : `Chính xác! Dòng ${lineIdx + 1} chính là chỗ cần kiểm tra. ${c.lineNote}`;
    } else {
      $('#suspectBanner').className = 'suspect-banner';
      $('#suspectText').textContent =
        c.kind === 'Scratch'
          ? `Đang chọn khối #${lineIdx + 1}. Khối này trông khá ổn — em hãy chạy thử rồi quan sát kỹ hơn khối làm lệch kết quả nhé!`
          : `Đang đánh dấu dòng ${lineIdx + 1}. Dòng này có vẻ bình thường — em hãy chạy từng bước và để ý dòng thay đổi kết quả nhé!`;
    }

    if (c.kind === 'Python') renderPythonTraceCode();
    else renderScratchStack();
  }

  /* ======================== KHU PYTHON ======================== */
  function renderPythonTraceCode() {
    const lines = String(currentProgram || '').split('\n');
    const activeLine = runResult && runResult.trace[stepIdx] ? runResult.trace[stepIdx].line : -1;
    const errLine = runResult && !runResult.ok ? runResult.errorLine : -1;

    $('#codeTrace').innerHTML = lines
      .map((lineText, idx) => {
        const cls = ['code-line'];
        if (idx === suspectPickedLine) cls.push('suspect');
        if (idx === activeLine) cls.push('active');
        if (idx === errLine) cls.push('error-highlight');
        const flag = idx === suspectPickedLine ? '<span class="line-flag">Nghi sai</span>' : '';
        return `<button type="button" role="listitem" class="${cls.join(' ')}" data-py-line="${idx}" ${idx === activeLine ? 'aria-current="step"' : ''}>
          <span class="lineno">${idx + 1}</span>
          <code>${esc(lineText || ' ')}</code>
          ${flag}
        </button>`;
      })
      .join('');

    all('[data-py-line]').forEach((btn) => {
      btn.addEventListener('click', () => pickSuspect(Number(btn.dataset.pyLine)));
    });
  }

  function renderPythonGuidedOptions(c) {
    $('#pyGuidedBox').open = false;
    $('#pyGuidedOptions').innerHTML = c.guidedOpts
      .map((opt, idx) => `<button type="button" data-py-guided="${idx}">Mẫu ${idx + 1}: ${esc(opt)}</button>`)
      .join('');

    all('[data-py-guided]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const optIdx = Number(btn.dataset.pyGuided);
        currentProgram = Verifier.getGuidedProgram(c, optIdx);
        $('#pyTextarea').value = currentProgram;
        editedDone = true;
        updateStepBadges();
        executeCurrent(true);
        setStatus('ready', 'Đã nạp mã mẫu', 'Bấm Chạy hoặc Kiểm thử tất cả');
      });
    });
  }

  $('#pyTextarea').addEventListener('keydown', (e) => {
    if (e.key === 'Tab') {
      e.preventDefault();
      const ta = e.target;
      const start = ta.selectionStart;
      const end = ta.selectionEnd;
      if (e.shiftKey) {
        const before = ta.value.slice(0, start);
        if (before.endsWith('    ')) {
          ta.value = before.slice(0, -4) + ta.value.slice(end);
          ta.selectionStart = ta.selectionEnd = start - 4;
        }
      } else {
        ta.value = ta.value.slice(0, start) + '    ' + ta.value.slice(end);
        ta.selectionStart = ta.selectionEnd = start + 4;
      }
    } else if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      e.preventDefault();
      $('#applyPy').click();
    }
  });

  $('#applyPy').addEventListener('click', () => {
    const c = currentCase();
    if (c.kind !== 'Python') return;
    currentProgram = $('#pyTextarea').value;
    editedDone = true;
    updateStepBadges();
    executeCurrent(true);
    if (runResult && runResult.ok) {
      setStatus('ready', 'Đã nạp mã mới', 'Bấm Chạy hoặc Kiểm thử tất cả');
    }
  });

  $('#resetPy').addEventListener('click', () => {
    const c = currentCase();
    if (c.kind !== 'Python') return;
    currentProgram = Verifier.getStarterProgram(c);
    $('#pyTextarea').value = currentProgram;
    executeCurrent(true);
    setStatus('ready', 'Đã khôi phục mã gốc', 'Mời em dò lỗi lại');
  });

  /* ======================== KHU SCRATCH (Kéo-thả lò xo + Chạm + Bàn phím) ======================== */
  function applyScratchReplacement(targetBlockId, paletteIdx) {
    const c = currentCase();
    const item = c.palette[paletteIdx];
    if (!item) return;

    const realTarget = targetBlockId || selectedBlockId || c.suspectBlockId;
    const res = ScratchVM.replaceBlockById(currentProgram, realTarget, item.block);
    if (!res.replaced) return;

    currentProgram = res.blocks;
    selectedBlockId = realTarget;
    editedDone = true;
    if (realTarget === c.suspectBlockId) locatedDone = true;
    updateStepBadges();

    executeCurrent(true);
    setStatus('ready', 'Đã lắp khối mới', 'Bấm Chạy hoặc Kiểm thử tất cả');

    // Spring snap feedback on replaced block
    const el = $(`[data-sc-block="${realTarget}"]`);
    if (el && root.dataset.reduce !== 'yes') {
      el.classList.remove('just-snapped');
      void el.offsetWidth;
      el.classList.add('just-snapped');
    }
  }

  function renderScratchStack() {
    const c = currentCase();
    const rows = ScratchVM.flattenBlocks(currentProgram);
    const curInput = customRunActive && runResult ? runResult.input : c.tests[fixture][0];
    const activeLine = runResult && runResult.trace[stepIdx] ? runResult.trace[stepIdx].line : -1;

    $('#scratchStack').innerHTML = rows
      .map((r) => {
        const isSelected = r.id === selectedBlockId;
        const isActive = r.line === activeLine;
        const cls = ['sc-block'];
        if (isSelected) cls.push('selected');
        if (isActive) cls.push('active');
        const label = ScratchVM.formatBlockText(r.block, curInput);
        if (r.isElseHeader) {
          return `<div class="${cls.join(' ')}" data-cat="control" style="--depth:${r.depth}" aria-hidden="true"><span>${esc(label)}</span></div>`;
        }
        return `<button type="button" role="listitem" class="${cls.join(' ')}" data-sc-block="${r.id}" data-sc-line="${r.line}" data-cat="${r.category}" style="--depth:${r.depth}" ${isActive ? 'aria-current="step"' : ''}>
          <span>${esc(label)}</span>
          ${isSelected ? '<span class="sc-block-badge">Đang chọn</span>' : ''}
        </button>`;
      })
      .join('');

    all('[data-sc-block]').forEach((btn) => {
      const bId = btn.dataset.scBlock;
      const bLine = Number(btn.dataset.scLine);
      btn.addEventListener('click', () => pickSuspect(bLine, bId));

      // HTML5 Drop target for spring drag-and-drop
      btn.addEventListener('dragover', (e) => {
        e.preventDefault();
        btn.classList.add('drop-over');
      });
      btn.addEventListener('dragleave', () => btn.classList.remove('drop-over'));
      btn.addEventListener('drop', (e) => {
        e.preventDefault();
        btn.classList.remove('drop-over');
        const pIdx = Number(e.dataTransfer.getData('text/plain'));
        if (!Number.isNaN(pIdx)) {
          applyScratchReplacement(bId, pIdx);
        }
      });
    });
  }

  function renderScratchPalette(c) {
    $('#scratchPalette').innerHTML = c.palette
      .map(
        (item, idx) => `<button type="button" class="palette-item" draggable="true" data-palette-idx="${idx}" aria-label="Thay khối bằng: ${esc(item.label)}">
          ${icon('grip')}
          <span>${esc(item.label)}</span>
          <span class="p-tag">${esc(item.tag)}</span>
        </button>`
      )
      .join('');

    all('[data-palette-idx]').forEach((btn) => {
      const idx = Number(btn.dataset.paletteIdx);

      // Click / Tap / Enter / Space fallback (100% accessible on touch & keyboard)
      btn.addEventListener('click', () => {
        applyScratchReplacement(selectedBlockId || c.suspectBlockId, idx);
      });

      // Desktop Drag
      btn.addEventListener('dragstart', (e) => {
        draggingPaletteIdx = idx;
        btn.classList.add('dragging');
        e.dataTransfer.effectAllowed = 'copy';
        e.dataTransfer.setData('text/plain', String(idx));
      });

      btn.addEventListener('dragend', () => {
        draggingPaletteIdx = -1;
        btn.classList.remove('dragging');
        all('.drop-over').forEach((el) => el.classList.remove('drop-over'));
      });
    });
  }

  $('#resetScratch').addEventListener('click', () => {
    const c = currentCase();
    if (c.kind !== 'Scratch') return;
    currentProgram = Verifier.getStarterProgram(c);
    selectedBlockId = null;
    executeCurrent(true);
    setStatus('ready', 'Đã khôi phục khối gốc', 'Mời em dò lỗi lại');
  });

  /* ======================== CHẠY & SA BÀN ======================== */
  function executeCurrent(clearVerify, customInputOverride = null) {
    stopPlayback();
    const c = currentCase();
    stepIdx = 0;
    previousVars = {};
    $('#viz').dataset.vizId = '';

    if (clearVerify) {
      verifySummary = null;
      $('#verdict').textContent = '';
      $('#verdict').className = 'verdict';
      $('#counterexampleBox').hidden = true;
      $('#reasonBox').hidden = true;
    }

    if (customInputOverride !== null) {
      customRunActive = true;
      runResult = Verifier.runSingle(c, currentProgram, customInputOverride);
    } else {
      customRunActive = false;
      runResult = Verifier.runFixture(c, currentProgram, fixture);
    }

    if (c.kind === 'Python') {
      if (!runResult.ok) {
        $('#pyError').hidden = false;
        $('#pyError').textContent = runResult.error;
      } else {
        $('#pyError').hidden = true;
      }
      renderPythonTraceCode();
    } else {
      renderScratchStack();
    }

    renderTests();
    if (!runResult.ok) {
      setStatus('fail', 'Lỗi lệnh', 'Xem thông báo màu đỏ');
      $('#stepMeter').textContent = '0/0 bước';
      $('#scrub').max = 0;
      $('#scrub').value = 0;
      $('#traceNote').textContent = runResult.error;
      $('#variables').innerHTML = '';
      $('#prev').disabled = true;
      $('#next').disabled = true;
      $('#play').disabled = true;
      return;
    }

    setStatus('ready', 'Sẵn sàng', 'Bấm Chạy hoặc Tiếp để dò từng bước');
    renderFrame();
  }

  function renderTests() {
    const c = currentCase();
    $('#testCountBadge').textContent = `${c.tests.length} ca kiểm gốc`;
    $('#testGrid').innerHTML = c.tests
      .map((t, i) => {
        const res = verifySummary ? verifySummary.results[i] : null;
        const isSelected = !customRunActive && fixture === i;
        return `<button type="button" data-fixture="${i}" aria-pressed="${isSelected}" class="test" ${res ? `data-pass="${res.pass}"` : ''}>
          <div class="test-top"><span>CA ${i + 1}</span><span class="test-tag">${esc(t[2] || '')}</span></div>
          <b>${esc(fmt(t[0]))}</b>
          <span class="test-exp">Mong đợi: ${esc(t[1])}</span>
          <span class="test-result">${res ? (res.pass ? '✓ Đạt' : '✕ Lệch') + ' · ra ' + esc(res.ok ? res.out : 'Lỗi') : 'Chưa kiểm'}</span>
        </button>`;
      })
      .join('');

    all('[data-fixture]').forEach((btn) => {
      btn.addEventListener('click', () => {
        fixture = Number(btn.dataset.fixture);
        executeCurrent(false);
      });
    });
  }

  function renderFrame() {
    if (!runResult || !runResult.trace.length) return;
    const c = currentCase();
    const frame = runResult.trace[stepIdx];
    const lastIdx = runResult.trace.length - 1;

    if (c.kind === 'Python') {
      all('[data-py-line]').forEach((el) => {
        const active = Number(el.dataset.pyLine) === frame.line;
        el.classList.toggle('active', active);
        if (active) el.setAttribute('aria-current', 'step');
        else el.removeAttribute('aria-current');
      });
    } else {
      all('[data-sc-block]').forEach((el) => {
        const active = Number(el.dataset.scLine) === frame.line;
        el.classList.toggle('active', active);
        if (active) el.setAttribute('aria-current', 'step');
        else el.removeAttribute('aria-current');
      });
    }

    $('#stepMeter').textContent = `${stepIdx}/${lastIdx} bước`;
    $('#scrub').max = lastIdx;
    $('#scrub').value = stepIdx;

    const state = frame.state || {};
    const entries = Object.entries(state);
    $('#variables').innerHTML = entries.length
      ? entries
          .map(([k, v]) => {
            const changed = previousVars[k] !== v;
            return `<div class="var ${changed ? 'changed' : ''}"><small>${esc(k)}${changed ? ' • đổi' : ''}</small><b>${esc(v)}</b></div>`;
          })
          .join('')
      : `<div class="var"><small>Dữ liệu vào</small><b>${esc(fmt(runResult.input))}</b></div>`;

    Visualizers.render($('#viz'), c, frame, runResult);
    previousVars = Object.assign({}, state);

    const endSuffix =
      stepIdx === lastIdx
        ? ` · Chương trình ra: ${runResult.out} · Mong đợi: ${runResult.expected}`
        : '';
    $('#traceNote').textContent = frame.note + endSuffix;

    $('#prev').disabled = stepIdx === 0;
    $('#next').disabled = stepIdx === lastIdx;
    $('#play').disabled = stepIdx === lastIdx;

    if (stepIdx === lastIdx) {
      stopPlayback();
      setStatus(
        runResult.pass ? 'match' : 'fail',
        runResult.pass ? 'Khớp ca này' : 'Phát hiện lệch',
        runResult.pass ? 'Hãy bấm Kiểm thử tất cả' : `${runResult.out} ≠ ${runResult.expected}`
      );
    } else if (!playing) {
      setStatus('ready', stepIdx ? `Đang dừng ở bước ${stepIdx}` : 'Sẵn sàng', stepIdx ? 'Có thể Lùi hoặc Tiếp' : 'Mời em chạy thử');
    }
  }

  function stopPlayback() {
    if (timer !== null) clearInterval(timer);
    timer = null;
    playing = false;
    const playBtn = $('#play');
    if (playBtn) playBtn.innerHTML = `${icon('play')}<span>Chạy</span>`;
  }

  function stepForward() {
    if (!runResult || !runResult.ok || stepIdx >= runResult.trace.length - 1) {
      stopPlayback();
      return;
    }
    stepIdx++;
    renderFrame();
  }

  function startPlayback() {
    if (!runResult || !runResult.ok || stepIdx >= runResult.trace.length - 1) return;
    playing = true;
    setStatus('running', 'Đang chạy', 'Quan sát dòng tín hiệu và biến');
    $('#play').innerHTML = `${icon('pause')}<span>Dừng</span>`;
    timer = setInterval(stepForward, Number($('#speed').value));
  }

  $('#play').addEventListener('click', () => {
    if (playing) {
      stopPlayback();
      setStatus('ready', 'Đã tạm dừng', 'Xem lại trạng thái biến');
    } else {
      startPlayback();
    }
  });
  $('#next').addEventListener('click', () => {
    stopPlayback();
    stepForward();
  });
  $('#prev').addEventListener('click', () => {
    stopPlayback();
    stepIdx = Math.max(0, stepIdx - 1);
    renderFrame();
  });
  $('#reset').addEventListener('click', () => {
    stopPlayback();
    stepIdx = 0;
    previousVars = {};
    renderFrame();
  });
  $('#speed').addEventListener('change', () => {
    if (playing) {
      stopPlayback();
      startPlayback();
    }
  });
  $('#scrub').addEventListener('input', (e) => {
    stopPlayback();
    stepIdx = Number(e.target.value);
    renderFrame();
  });

  /* ======================== GỢI Ý 3 TẦNG ======================== */
  $('#hintBtn').addEventListener('click', () => {
    const c = currentCase();
    if (hintTier >= c.hints.length) return;
    hintTier++;
    $('#hintList').hidden = false;
    const item = document.createElement('div');
    item.className = 'hint-item';
    item.textContent = c.hints[hintTier - 1];
    $('#hintList').appendChild(item);

    if (hintTier >= c.hints.length) {
      $('#hintBtnLabel').textContent = 'Đã mở hết 3 tầng gợi ý';
      $('#hintBtn').disabled = true;
    } else {
      $('#hintBtnLabel').textContent = `Mở gợi ý tiếp (Tầng ${hintTier + 1}/${c.hints.length})`;
    }
  });

  /* ======================== KIỂM THỬ TẤT CẢ & PHẢN VÍ DỤ ======================== */
  $('#verify').addEventListener('click', () => {
    stopPlayback();
    const c = currentCase();
    if (c.kind === 'Python') {
      currentProgram = $('#pyTextarea').value;
    }

    verifySummary = Verifier.verifyAll(c, currentProgram);
    renderTests();

    const ok = verifySummary.passedCount;
    const total = verifySummary.totalCount;

    if (verifySummary.allPass) {
      progress[c.id] = true;
      store.set('solved', progress);
      updateProgressChip();
      updateStepBadges();

      $('#verdict').className = 'verdict pass';
      $('#verdict').textContent = `${ok}/${total} ca đạt! Chương trình đã vượt qua toàn bộ bộ kiểm.`;
      $('#counterexampleBox').hidden = true;
      $('#reasonBox').hidden = false;
      setStatus('pass', 'Đã kiểm chứng', `${ok}/${total} ca đạt`);
    } else {
      $('#verdict').className = 'verdict fail';
      $('#verdict').textContent = `Mới đạt ${ok}/${total} ca. Chưa ghi hoàn thành — hãy xem phản ví dụ bên dưới!`;
      $('#reasonBox').hidden = true;
      setStatus('fail', 'Còn lỗi', `${ok}/${total} ca đạt`);

      const ce = verifySummary.counterexample;
      if (ce) {
        $('#counterexampleBox').hidden = false;
        $('#counterexampleText').textContent = ce.ok
          ? `Ca ${ce.fixtureIndex + 1} (dữ liệu: ${fmt(ce.input)}): Chương trình ra ${ce.out}, nhưng mong đợi là ${ce.expected}.`
          : `Ca ${ce.fixtureIndex + 1} (dữ liệu: ${fmt(ce.input)}): Chương trình gặp lỗi — ${ce.error}`;
        $('#openCounterexample').onclick = () => {
          fixture = ce.fixtureIndex;
          executeCurrent(false);
        };
      }
    }
  });

  /* ======================== DỮ LIỆU TỰ NHẬP ======================== */
  $('#runCustomBtn').addEventListener('click', () => {
    const c = currentCase();
    if (c.kind === 'Python') currentProgram = $('#pyTextarea').value;
    const res = Verifier.runCustom(c, currentProgram, $('#customInput').value);
    const fb = $('#customFeedback');
    fb.hidden = false;

    if (!res.valid) {
      fb.className = 'custom-feedback err';
      fb.textContent = res.error;
      return;
    }

    executeCurrent(false, res.input);
    if (!res.result.ok) {
      fb.className = 'custom-feedback err';
      fb.textContent = `Dữ liệu "${res.formattedInput}": gặp lỗi — ${res.result.error}`;
    } else if (res.result.pass) {
      fb.className = 'custom-feedback ok';
      fb.textContent = `✓ Với "${res.formattedInput}": ra ${res.result.out} (khớp mong đợi ${res.result.expected}). Đã nạp lên sa bàn!`;
    } else {
      fb.className = 'custom-feedback err';
      fb.textContent = `✕ Với "${res.formattedInput}": chương trình ra ${res.result.out}, nhưng mong đợi là ${res.result.expected}. Bấm Chạy trên sa bàn để soi!`;
    }
  });

  /* ======================== NÊU LÝ DO SỬA ======================== */
  function renderReasonChoices(c) {
    $('#reasonFeedback').hidden = true;
    $('#reasonChoices').innerHTML = c.reasons
      .map((r, idx) => `<button type="button" data-reason="${idx}">${esc(r.text)}</button>`)
      .join('');

    all('[data-reason]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const idx = Number(btn.dataset.reason);
        const picked = c.reasons[idx];
        all('[data-reason]').forEach((b, i) => {
          b.dataset.state = c.reasons[i].correct ? 'correct' : i === idx ? 'wrong' : '';
        });
        $('#reasonFeedback').hidden = false;
        $('#reasonFeedback').textContent = picked.correct
          ? 'Tuyệt vời! Em đã hiểu đúng bản chất nguyên nhân gây lỗi.'
          : 'Chưa đúng lắm — em hãy đọc kỹ đáp án viền xanh nhé!';
      });
    });
  }

  $('#studentNote').addEventListener('input', (e) => {
    notes[caseId] = e.target.value;
    store.set('notes', notes);
  });

  /* Khởi chạy lần đầu: tính bộ đếm thật cho màn chào & kho bài */
  renderCatalog(0);
  onScroll();
})();
