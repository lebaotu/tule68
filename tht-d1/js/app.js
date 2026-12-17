/* ===== Bộ điều khiển chính ứng dụng Soạn đề Tin học trẻ Bảng D1 =====
 * Tác giả: Lê Bảo Tú – Giáo viên Tin học – Trường Tiểu học Huỳnh Ngọc Huệ
 */
(function (global) {
  'use strict';

  const LS_THEME = 'tht-d1-theme';
  const $ = function (id) { return document.getElementById(id); };

  const ALT_BACKDROPS = [
    { name: 'Khu vườn hoa lá', assetKey: 'garden' },
    { name: 'Bầu trời xanh', assetKey: 'bluesky' },
    { name: 'Sân trường nắng sớm', assetKey: 'school' },
    { name: 'Đồng cỏ xanh mát', assetKey: 'meadow' },
    { name: 'Công viên cây xanh', assetKey: 'park' },
    { name: 'Bờ cát nắng vàng', assetKey: 'beach' },
    { name: 'Bầu trời sao đêm', assetKey: 'space' },
    { name: 'Phòng học vui vẻ', assetKey: 'classroom' },
    { name: 'Sân khấu hội diễn', assetKey: 'stage' }
  ];

  const ALT_PLAYERS = [
    { name: 'Mèo Scratch', assetKey: 'cat' },
    { name: 'Chú ong', assetKey: 'bee' },
    { name: 'Chim cánh cụt', assetKey: 'penguin' },
    { name: 'Rô-bốt trợ lý', assetKey: 'robot' },
    { name: 'Cánh bướm', assetKey: 'butterfly' },
    { name: 'Chú cua đỏ', assetKey: 'crab' },
    { name: 'Chú cá nhỏ', assetKey: 'fish' }
  ];

  const state = {
    themePref: 'auto',
    activeTab: 'bank',
    currentExam: null,
    pendingPinAction: null
  };

  function bank() {
    return Array.isArray(global.D1_BANK) ? global.D1_BANK : [];
  }

  function cloneExam(src) {
    const c = JSON.parse(JSON.stringify(src));
    c.sourceCode = c.sourceCode || c.code;
    c.year = c.year || '2026-2027';
    c.contestName = c.contestName || 'HỘI THI TIN HỌC TRẺ CẤP TRƯỜNG';
    return c;
  }

  /* ===== TOAST ===== */
  let toastTimer = null;
  function showToast(msg) {
    const el = $('toast');
    if (!el) return;
    el.textContent = msg;
    el.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.hidden = true; }, 3200);
  }

  /* ===== THEME ===== */
  function applyTheme(pref) {
    if (pref !== 'light' && pref !== 'dark') pref = 'auto';
    state.themePref = pref;
    try { localStorage.setItem(LS_THEME, pref); } catch (_) {}
    const dark = pref === 'dark' || (pref === 'auto' && window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches);
    document.documentElement.setAttribute('data-theme', dark ? 'dark' : 'light');
    document.documentElement.setAttribute('data-theme-pref', pref);
    const titleKey = pref === 'auto' ? 'themeAuto' : (pref === 'light' ? 'themeLight' : 'themeDark');
    const titleText = global.D1I18n ? global.D1I18n.t(titleKey) : titleKey;
    document.querySelectorAll('.theme-btn').forEach(function (btn) {
      btn.setAttribute('data-mode', pref);
      btn.setAttribute('title', titleText);
      btn.setAttribute('aria-label', titleText);
    });
  }

  function cycleTheme() {
    const order = ['auto', 'light', 'dark'];
    applyTheme(order[(order.indexOf(state.themePref) + 1) % order.length]);
  }

  /* ===== PIN ===== */
  function updateLockUI() {
    const unlocked = !!(global.D1Pin && global.D1Pin.isUnlocked());
    const tip = global.D1I18n ? global.D1I18n.t(unlocked ? 'lockUnlocked' : 'lockLocked') : '';
    document.querySelectorAll('.btn-lock').forEach(function (btn) {
      btn.classList.toggle('unlocked', unlocked);
      btn.setAttribute('title', tip);
      btn.setAttribute('aria-label', tip);
      const icL = btn.querySelector('.icon-locked');
      const icU = btn.querySelector('.icon-unlocked');
      if (icL) icL.hidden = unlocked;
      if (icU) icU.hidden = !unlocked;
    });
  }

  function requirePin(onSuccess) {
    if (global.D1Pin && global.D1Pin.isUnlocked()) {
      onSuccess();
      return;
    }
    state.pendingPinAction = onSuccess;
    const dlg = $('pinDialog');
    const inp = $('pinInput');
    const notice = $('pinNotice');
    if (notice) notice.textContent = '';
    if (inp) inp.value = '';
    if (dlg && typeof dlg.showModal === 'function') {
      dlg.showModal();
      if (inp) setTimeout(function () { inp.focus(); }, 40);
    }
  }

  function openApp(tabName) {
    const w = $('welcomeScreen');
    const a = $('appShell');
    if (w) w.hidden = true;
    if (a) a.hidden = false;
    switchTab(tabName || 'bank');
  }

  function showWelcome() {
    const w = $('welcomeScreen');
    const a = $('appShell');
    if (a) a.hidden = true;
    if (w) w.hidden = false;
  }

  function switchTab(tab) {
    const protectedTabs = { compose: true, answer: true, history: true };
    if (protectedTabs[tab] && !(global.D1Pin && global.D1Pin.isUnlocked())) {
      requirePin(function () { switchTab(tab); });
      return;
    }
    state.activeTab = tab;
    document.querySelectorAll('#navTabs button[data-tab]').forEach(function (b) {
      b.classList.toggle('on', b.getAttribute('data-tab') === tab);
    });
    document.querySelectorAll('.tab-pane').forEach(function (pane) {
      pane.hidden = pane.id !== 'pane-' + tab;
    });
    renderTab(tab);
  }

  /* ===== NGÂN HÀNG ĐỀ (CÔNG KHAI) ===== */
  function uniqueTopics() {
    const set = new Set();
    bank().forEach(function (item) { if (item.topic) set.add(item.topic); });
    return Array.from(set);
  }

  function populateTopicSelects() {
    const topics = uniqueTopics();
    ['cfgTopic', 'bankTopicFilter'].forEach(function (id) {
      const sel = $(id);
      if (!sel) return;
      sel.innerHTML = '<option value="all">Tất cả chủ đề</option>' +
        topics.map(function (tp) {
          return '<option value="' + tp.replace(/"/g, '&quot;') + '">' + tp + '</option>';
        }).join('');
    });
  }

  function levelBadgeClass(level) {
    if (level === 'easy') return 'pill-easy';
    if (level === 'medium') return 'pill-medium';
    return 'pill-hard';
  }

  function renderBankList() {
    const listEl = $('bankList');
    if (!listEl) return;
    const q = ($('bankSearch') ? $('bankSearch').value : '').trim().toLowerCase();
    const lv = $('bankLevelFilter') ? $('bankLevelFilter').value : 'all';
    const tp = $('bankTopicFilter') ? $('bankTopicFilter').value : 'all';

    const items = bank().filter(function (item) {
      if (lv !== 'all' && item.level !== lv) return false;
      if (tp !== 'all' && item.topic !== tp) return false;
      if (q) {
        const hay = (item.code + ' ' + item.title + ' ' + item.topic + ' ' + item.story + ' ' +
          (item.sprites || []).map(function (s) { return s.name; }).join(' ')).toLowerCase();
        if (hay.indexOf(q) < 0) return false;
      }
      return true;
    });

    const badge = $('bankCountBadge');
    if (badge) badge.textContent = items.length + ' / ' + bank().length + ' đề';

    if (!items.length) {
      listEl.innerHTML = '<div class="card"><p style="margin:0;color:var(--muted)">Không tìm thấy đề phù hợp với bộ lọc hiện tại.</p></div>';
      return;
    }

    listEl.innerHTML = items.map(function (item) {
      const spNames = (item.sprites || []).map(function (s) { return s.name; }).join(', ');
      return '<article class="bank-item">' +
        '<div class="row">' +
          '<span class="pill pill-code">' + item.code + '</span>' +
          '<span class="pill ' + levelBadgeClass(item.level) + '">' + item.levelLabel + '</span>' +
          '<span class="pill pill-topic">' + item.topic + '</span>' +
        '</div>' +
        '<h3>' + item.title + '</h3>' +
        '<p class="story-snippet">' + item.story + '</p>' +
        '<div style="font-size:0.8rem;color:var(--muted)"><b>Nhân vật:</b> ' + spNames + '</div>' +
        '<div class="bank-item-foot">' +
          '<span style="font-size:0.8rem;color:var(--muted)">60 phút · 10,0 điểm</span>' +
          '<div class="row">' +
            '<button type="button" class="btn-sm" data-act="view-sample" data-code="' + item.code + '">Xem đề mẫu</button>' +
            '<button type="button" class="btn-primary btn-sm" data-act="edit-compose" data-code="' + item.code + '">Soạn / Biên tập</button>' +
          '</div>' +
        '</div>' +
      '</article>';
    }).join('');
  }

  /* ===== SOẠN ĐỀ & BIÊN TẬP (CẦN PIN) ===== */
  function refreshScenarioSelect() {
    const sel = $('cfgScenario');
    if (!sel) return;
    const lv = $('cfgLevel') ? $('cfgLevel').value : 'all';
    const tp = $('cfgTopic') ? $('cfgTopic').value : 'all';
    const filtered = bank().filter(function (x) {
      return (lv === 'all' || x.level === lv) && (tp === 'all' || x.topic === tp);
    });
    sel.innerHTML = filtered.map(function (x) {
      return '<option value="' + x.code + '">[' + x.code + ' · ' + x.levelLabel + '] ' + x.title + '</option>';
    }).join('');
    if (state.currentExam && filtered.some(function (x) { return x.code === state.currentExam.sourceCode; })) {
      sel.value = state.currentExam.sourceCode;
    }
  }

  function renderRubricEditor() {
    const box = $('rubricEditor');
    if (!box || !state.currentExam) return;
    const rows = state.currentExam.rubric || [];
    box.innerHTML = rows.map(function (r, idx) {
      return '<div class="rubric-editor-row" data-ridx="' + idx + '">' +
        '<input type="text" class="rub-text" value="' + String(r.criteria || '').replace(/"/g, '&quot;') + '">' +
        '<input type="number" class="rub-pts" min="0.25" max="10" step="0.25" value="' + Number(r.maxPoints || 0) + '">' +
        '<button type="button" class="btn-danger btn-sm rub-del" title="Xóa dòng" style="padding:6px 0">×</button>' +
      '</div>';
    }).join('');
    updateRubricSum();
  }

  function updateRubricSum() {
    const badge = $('rubricSumBadge');
    if (!badge || !state.currentExam) return;
    const total = global.D1Export.sumRubric(state.currentExam);
    const ok = Math.abs(total - 10) < 1e-6;
    badge.className = 'sum-badge ' + (ok ? 'sum-ok' : 'sum-bad');
    badge.textContent = 'Tổng: ' + global.D1Export.fmtPt(total) + ' / 10,0 điểm' + (ok ? '' : ' (cần đúng 10,0)');
  }

  function updateSimilarityBanner() {
    const el = $('similarityWarning');
    if (!el || !state.currentExam || !global.D1History) return;
    const res = global.D1History.checkSimilarity(state.currentExam);
    if (res.similar) {
      el.hidden = false;
      el.innerHTML = '<b>Cảnh báo trùng lặp với lịch sử:</b> ' + res.reason + ' Thầy có thể bấm "Tạo đề ngẫu nhiên theo mức" hoặc biên tập lại nội dung.';
    } else {
      el.hidden = true;
      el.textContent = '';
    }
  }

  function loadExamIntoForm(exam) {
    state.currentExam = cloneExam(exam);
    if ($('edCode')) $('edCode').value = state.currentExam.code || 'D1-001';
    if ($('edYear')) $('edYear').value = state.currentExam.year || '2026-2027';
    if ($('edDuration')) $('edDuration').value = state.currentExam.duration || 60;
    if ($('edSubmitFile')) $('edSubmitFile').value = state.currentExam.submitFile || 'D1.sb3';
    if ($('edContestName')) $('edContestName').value = state.currentExam.contestName || 'HỘI THI TIN HỌC TRẺ CẤP TRƯỜNG';
    if ($('edTitle')) $('edTitle').value = state.currentExam.title || '';
    if ($('edBackdrops')) $('edBackdrops').value = (state.currentExam.backdrops || []).map(function (b) { return b.name; }).join(', ');
    if ($('edSprites')) $('edSprites').value = (state.currentExam.sprites || []).map(function (s) { return s.name; }).join(', ');
    if ($('edStory')) $('edStory').value = state.currentExam.story || '';
    if ($('edPart1')) $('edPart1').value = (state.currentExam.part1 || []).join('\n');
    if ($('edPart2')) $('edPart2').value = (state.currentExam.part2 || []).join('\n');
    renderRubricEditor();
    updateSimilarityBanner();
  }

  function syncFormToCurrentExam() {
    if (!state.currentExam) return;
    const ex = state.currentExam;
    ex.code = ($('edCode').value || ex.code || 'D1-001').trim();
    ex.year = ($('edYear').value || '2026-2027').trim();
    ex.duration = Math.max(30, Number($('edDuration').value) || 60);
    ex.submitFile = ($('edSubmitFile').value || 'D1.sb3').trim();
    ex.contestName = ($('edContestName').value || 'HỘI THI TIN HỌC TRẺ CẤP TRƯỜNG').trim();
    ex.title = ($('edTitle').value || ex.title || '').trim().toUpperCase();
    ex.story = ($('edStory').value || '').trim();
    ex.part1 = ($('edPart1').value || '').split('\n').map(function (s) { return s.trim(); }).filter(Boolean);
    ex.part2 = ($('edPart2').value || '').split('\n').map(function (s) { return s.trim(); }).filter(Boolean);

    const bdNames = ($('edBackdrops').value || '').split(',').map(function (s) { return s.trim(); }).filter(Boolean);
    if (bdNames.length) {
      ex.backdrops = bdNames.map(function (nm, idx) {
        const prev = (ex.backdrops && ex.backdrops[idx]) || { assetKey: 'bluesky' };
        return { name: nm, assetKey: prev.assetKey || 'bluesky' };
      });
    }

    const spNames = ($('edSprites').value || '').split(',').map(function (s) { return s.trim(); }).filter(Boolean);
    if (spNames.length) {
      ex.sprites = spNames.map(function (nm, idx) {
        const prev = (ex.sprites && ex.sprites[idx]) || { assetKey: 'cat', role: 'Nhân vật', x: -120 + idx * 90, y: 0, size: 75, needSprite3: idx > 0 };
        return Object.assign({}, prev, { name: nm });
      });
    }

    const rubRows = [];
    document.querySelectorAll('#rubricEditor .rubric-editor-row').forEach(function (row) {
      const c = row.querySelector('.rub-text').value.trim();
      const p = Number(row.querySelector('.rub-pts').value) || 0;
      if (c) rubRows.push({ criteria: c, maxPoints: Math.round(p * 100) / 100 });
    });
    if (rubRows.length) ex.rubric = rubRows;
    updateRubricSum();
    updateSimilarityBanner();
  }

  function pickRandomExam(levelFilter, topicFilter) {
    const lv = levelFilter || 'all';
    const tp = topicFilter || 'all';
    const pool = bank().filter(function (x) {
      return (lv === 'all' || x.level === lv) && (tp === 'all' || x.topic === tp);
    });
    if (!pool.length) return bank()[0];
    const used = new Set((global.D1History ? global.D1History.list() : []).map(function (h) {
      return h.exam && (h.exam.sourceCode || h.exam.code);
    }));
    const fresh = pool.filter(function (x) { return !used.has(x.code); });
    const srcPool = fresh.length ? fresh : pool;
    const picked = srcPool[Math.floor(Math.random() * srcPool.length)];
    return cloneExam(picked);
  }

  function balanceRubricTo10() {
    if (!state.currentExam || !state.currentExam.rubric || !state.currentExam.rubric.length) return;
    syncFormToCurrentExam();
    const list = state.currentExam.rubric;
    const total = global.D1Export.sumRubric(state.currentExam);
    const diff = Math.round((10 - total) * 4) / 4;
    if (Math.abs(diff) < 1e-6) {
      showToast('Tổng điểm đã đúng 10,0 điểm.');
      return;
    }
    const target = list[0];
    const nextVal = Math.max(0.25, Math.round((Number(target.maxPoints || 0) + diff) * 4) / 4);
    target.maxPoints = nextVal;
    const remain = Math.round((10 - global.D1Export.sumRubric(state.currentExam)) * 4) / 4;
    if (Math.abs(remain) > 1e-6 && list.length > 1) {
      list[list.length - 1].maxPoints = Math.max(0.25, Math.round((list[list.length - 1].maxPoints + remain) * 4) / 4);
    }
    renderRubricEditor();
    showToast('Đã cân bằng thang điểm về đúng 10,0 điểm.');
  }

  function shuffleFlavor() {
    if (!state.currentExam) return;
    syncFormToCurrentExam();
    const ex = state.currentExam;
    if (ex.templateType !== 'draw_stage' && ex.backdrops && ex.backdrops.length) {
      const altBd = ALT_BACKDROPS[Math.floor(Math.random() * ALT_BACKDROPS.length)];
      ex.backdrops[0] = { name: altBd.name, assetKey: altBd.assetKey };
    }
    if (ex.templateType !== 'draw_stage' && ex.sprites && ex.sprites.length) {
      const altPl = ALT_PLAYERS[Math.floor(Math.random() * ALT_PLAYERS.length)];
      const oldName = ex.sprites[0].name;
      ex.sprites[0].name = altPl.name;
      ex.sprites[0].assetKey = altPl.assetKey;
      if (oldName && oldName !== altPl.name) {
        ex.story = ex.story.split(oldName).join(altPl.name);
        ex.part1 = ex.part1.map(function (ln) { return ln.split(oldName).join(altPl.name); });
      }
    }
    loadExamIntoForm(ex);
    showToast('Đã đổi nhân vật chính và phông nền mới.');
  }

  /* ===== XEM ĐỀ & ĐÁP ÁN ===== */
  function renderPreviewPaper() {
    if (!state.currentExam && bank().length) state.currentExam = cloneExam(bank()[0]);
    const sheet = $('examPaperSheet');
    if (sheet && state.currentExam) {
      sheet.innerHTML = global.D1Export.renderExamPaperHtml(state.currentExam);
    }
    const hdr = $('previewHeaderTitle');
    if (hdr && state.currentExam) {
      hdr.textContent = 'Đề thi: ' + state.currentExam.title + ' (' + state.currentExam.code + ')';
    }
  }

  function renderAnswerPaper() {
    if (!state.currentExam && bank().length) state.currentExam = cloneExam(bank()[0]);
    const sheet = $('answerPaperSheet');
    if (sheet && state.currentExam) {
      sheet.innerHTML = global.D1Export.renderAnswerPaperHtml(state.currentExam);
    }
  }

  /* ===== LỊCH SỬ ===== */
  function renderHistoryList() {
    const box = $('historyList');
    if (!box || !global.D1History) return;
    const q = ($('historySearch') ? $('historySearch').value : '').trim().toLowerCase();
    const list = global.D1History.list().filter(function (item) {
      if (!q) return true;
      const hay = (item.code + ' ' + item.title + ' ' + item.year + ' ' + item.levelLabel).toLowerCase();
      return hay.indexOf(q) >= 0;
    });
    if (!list.length) {
      box.innerHTML = '<div class="notice-box">Chưa có đề nào trong lịch sử. Thầy hãy bấm "Lưu lịch sử" ở mục Soạn đề sau khi hoàn thiện đề thi.</div>';
      return;
    }
    box.innerHTML = list.map(function (item) {
      const dt = item.savedAt ? new Date(item.savedAt).toLocaleString('vi-VN') : '';
      return '<div class="history-row">' +
        '<div>' +
          '<strong>' + item.code + ' · ' + item.title + '</strong>' +
          '<div style="font-size:0.82rem;color:var(--muted)">Mức: ' + item.levelLabel + ' · Năm học: ' + item.year + ' · Lưu lúc: ' + dt + '</div>' +
        '</div>' +
        '<div class="row">' +
          '<button type="button" class="btn-sm" data-hact="open-preview" data-hid="' + item.id + '">Xem đề</button>' +
          '<button type="button" class="btn-primary btn-sm" data-hact="open-compose" data-hid="' + item.id + '">Mở biên tập</button>' +
          '<button type="button" class="btn-danger btn-sm" data-hact="delete" data-hid="' + item.id + '">Xóa</button>' +
        '</div>' +
      '</div>';
    }).join('');
  }

  function renderTab(tab) {
    if (tab === 'bank') renderBankList();
    else if (tab === 'compose') {
      if (!state.currentExam && bank().length) loadExamIntoForm(bank()[0]);
      refreshScenarioSelect();
      updateSimilarityBanner();
    } else if (tab === 'preview') renderPreviewPaper();
    else if (tab === 'answer') renderAnswerPaper();
    else if (tab === 'history') renderHistoryList();
  }

  function printPane(paneId) {
    document.querySelectorAll('.tab-pane').forEach(function (p) {
      p.classList.toggle('print-active', p.id === paneId);
    });
    window.print();
  }

  function setStatus(id, msg, isErr) {
    const el = $(id);
    if (!el) return;
    if (!msg) { el.hidden = true; el.textContent = ''; return; }
    el.hidden = false;
    el.className = 'notice-box ' + (isErr ? 'notice-err' : 'notice-ok');
    el.textContent = msg;
  }

  /* ===== KHỞI TẠO SỰ KIỆN ===== */
  function initApp() {
    let savedTheme = 'auto';
    try { savedTheme = localStorage.getItem(LS_THEME) || 'auto'; } catch (_) {}
    applyTheme(savedTheme);
    if (window.matchMedia) {
      const mq = window.matchMedia('(prefers-color-scheme: dark)');
      if (mq.addEventListener) {
        mq.addEventListener('change', function () {
          if (state.themePref === 'auto') applyTheme('auto');
        });
      }
    }
    if (global.D1I18n) global.D1I18n.applyDom();
    updateLockUI();

    const countEl = $('statBankCount');
    if (countEl && bank().length) countEl.textContent = String(bank().length);
    const illCountEl = $('statIllustCount');
    if (illCountEl && bank().length) illCountEl.textContent = String(bank().length * 2);

    // Hộp thoại Giấy phép và ghi công
    document.querySelectorAll('.btn-open-license').forEach(function (btn) {
      btn.addEventListener('click', function () {
        const dlg = $('licenseDialog');
        if (dlg && typeof dlg.showModal === 'function') dlg.showModal();
      });
    });
    if ($('licenseClose')) {
      $('licenseClose').addEventListener('click', function () {
        if ($('licenseDialog')) $('licenseDialog').close();
      });
    }

    populateTopicSelects();
    if (bank().length) loadExamIntoForm(bank()[0]);
    refreshScenarioSelect();

    // Theme, Lang, Lock
    document.querySelectorAll('.theme-btn').forEach(function (btn) { btn.addEventListener('click', cycleTheme); });
    document.querySelectorAll('.btn-lang').forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (global.D1I18n) global.D1I18n.toggleLang();
        applyTheme(state.themePref);
        updateLockUI();
      });
    });
    document.querySelectorAll('.btn-lock').forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (global.D1Pin && global.D1Pin.isUnlocked()) {
          global.D1Pin.setUnlocked(false);
          updateLockUI();
          showToast('Đã khóa chế độ giáo viên.');
          if (state.activeTab === 'compose' || state.activeTab === 'answer' || state.activeTab === 'history') {
            switchTab('bank');
          }
        } else {
          requirePin(function () {
            updateLockUI();
            showToast('Đã mở khóa chế độ giáo viên.');
          });
        }
      });
    });

    // Welcome CTA
    if ($('btnStartApp')) {
      $('btnStartApp').addEventListener('click', function () {
        requirePin(function () { updateLockUI(); openApp('compose'); });
      });
    }
    if ($('btnPublicBank')) {
      $('btnPublicBank').addEventListener('click', function () { openApp('bank'); });
    }
    document.querySelectorAll('.w-quick-btn[data-quick-level]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        const lv = btn.getAttribute('data-quick-level');
        requirePin(function () {
          updateLockUI();
          if ($('cfgLevel')) $('cfgLevel').value = lv;
          loadExamIntoForm(pickRandomExam(lv, 'all'));
          openApp('compose');
          showToast('Đã chọn ngẫu nhiên đề ' + state.currentExam.title + '.');
        });
      });
    });

    if ($('btnBackWelcome')) {
      $('btnBackWelcome').addEventListener('click', function (e) { e.preventDefault(); showWelcome(); });
    }

    // Navigation tabs
    document.querySelectorAll('#navTabs button[data-tab]').forEach(function (btn) {
      btn.addEventListener('click', function () { switchTab(btn.getAttribute('data-tab')); });
    });

    // PIN dialog
    if ($('pinClose')) {
      $('pinClose').addEventListener('click', function () {
        state.pendingPinAction = null;
        if ($('pinDialog')) $('pinDialog').close();
      });
    }
    if ($('pinForm')) {
      $('pinForm').addEventListener('submit', async function (e) {
        e.preventDefault();
        const inp = $('pinInput');
        const notice = $('pinNotice');
        const res = await global.D1Pin.verify(inp ? inp.value : '');
        if (res.ok) {
          if ($('pinDialog')) $('pinDialog').close();
          updateLockUI();
          const act = state.pendingPinAction;
          state.pendingPinAction = null;
          if (typeof act === 'function') act();
        } else if (res.lockedSec) {
          if (notice) notice.textContent = global.D1I18n.t('pinLocked', res.lockedSec);
        } else {
          if (notice) notice.textContent = global.D1I18n.t('pinWrong', res.left);
          if (inp) { inp.value = ''; inp.focus(); }
        }
      });
    }

    // Bank filters & delegation
    ['bankSearch', 'bankLevelFilter', 'bankTopicFilter'].forEach(function (id) {
      const el = $(id);
      if (el) el.addEventListener(id === 'bankSearch' ? 'input' : 'change', renderBankList);
    });
    if ($('bankList')) {
      $('bankList').addEventListener('click', function (e) {
        const btn = e.target.closest('button[data-act]');
        if (!btn) return;
        const code = btn.getAttribute('data-code');
        const found = bank().find(function (x) { return x.code === code; });
        if (!found) return;
        if (btn.getAttribute('data-act') === 'view-sample') {
          loadExamIntoForm(found);
          switchTab('preview');
        } else if (btn.getAttribute('data-act') === 'edit-compose') {
          requirePin(function () {
            updateLockUI();
            loadExamIntoForm(found);
            switchTab('compose');
          });
        }
      });
    }

    // Compose controls
    ['cfgLevel', 'cfgTopic'].forEach(function (id) {
      if ($(id)) $(id).addEventListener('change', refreshScenarioSelect);
    });
    if ($('cfgScenario')) {
      $('cfgScenario').addEventListener('change', function () {
        const code = $('cfgScenario').value;
        const found = bank().find(function (x) { return x.code === code; });
        if (found) loadExamIntoForm(found);
      });
    }
    if ($('btnRandomExam')) {
      $('btnRandomExam').addEventListener('click', function () {
        const lv = $('cfgLevel') ? $('cfgLevel').value : 'all';
        const tp = $('cfgTopic') ? $('cfgTopic').value : 'all';
        const picked = pickRandomExam(lv, tp);
        loadExamIntoForm(picked);
        refreshScenarioSelect();
        showToast('Đã tạo đề ngẫu nhiên: ' + picked.title);
      });
    }
    if ($('btnShuffleFlavor')) $('btnShuffleFlavor').addEventListener('click', shuffleFlavor);
    if ($('btnResetScenario')) {
      $('btnResetScenario').addEventListener('click', function () {
        const sc = state.currentExam && state.currentExam.sourceCode;
        const orig = bank().find(function (x) { return x.code === sc; }) || bank()[0];
        if (orig) { loadExamIntoForm(orig); showToast('Đã khôi phục nội dung kịch bản gốc.'); }
      });
    }

    // Live rubric editor events
    if ($('rubricEditor')) {
      $('rubricEditor').addEventListener('input', syncFormToCurrentExam);
      $('rubricEditor').addEventListener('click', function (e) {
        const del = e.target.closest('.rub-del');
        if (!del) return;
        const row = del.closest('.rubric-editor-row');
        const idx = Number(row.getAttribute('data-ridx'));
        if (state.currentExam.rubric.length <= 1) {
          showToast('Cần giữ lại ít nhất 1 tiêu chí chấm.');
          return;
        }
        state.currentExam.rubric.splice(idx, 1);
        renderRubricEditor();
      });
    }
    if ($('btnAddRubric')) {
      $('btnAddRubric').addEventListener('click', function () {
        syncFormToCurrentExam();
        state.currentExam.rubric.push({ criteria: 'Tiêu chí đánh giá bổ sung', maxPoints: 0.5 });
        renderRubricEditor();
      });
    }
    if ($('btnBalanceRubric')) $('btnBalanceRubric').addEventListener('click', balanceRubricTo10);

    ['edCode', 'edTitle', 'edStory', 'edPart1'].forEach(function (id) {
      if ($(id)) $(id).addEventListener('input', syncFormToCurrentExam);
    });

    if ($('btnApplyCompose')) {
      $('btnApplyCompose').addEventListener('click', function () {
        syncFormToCurrentExam();
        const total = global.D1Export.sumRubric(state.currentExam);
        if (Math.abs(total - 10) > 1e-6) {
          showToast('Tổng điểm thang chấm phải đúng 10,0 điểm (hiện là ' + global.D1Export.fmtPt(total) + ').');
          return;
        }
        switchTab('preview');
      });
    }
    if ($('btnSaveHistory')) {
      $('btnSaveHistory').addEventListener('click', function () {
        syncFormToCurrentExam();
        const total = global.D1Export.sumRubric(state.currentExam);
        if (Math.abs(total - 10) > 1e-6) {
          showToast('Vui lòng cân bằng thang điểm đúng 10,0 điểm trước khi lưu.');
          return;
        }
        global.D1History.save(state.currentExam);
        updateSimilarityBanner();
        showToast('Đã lưu đề ' + state.currentExam.code + ' vào lịch sử trên máy.');
      });
    }

    // Export Exam actions
    if ($('btnPrintExam')) $('btnPrintExam').addEventListener('click', function () { printPane('pane-preview'); });
    if ($('btnDlExamDocx')) {
      $('btnDlExamDocx').addEventListener('click', async function () {
        const slug = global.D1Export.slugFile(state.currentExam.code);
        setStatus('exportStatusBar', 'Đang tạo tệp Word kèm 2 hình minh họa…');
        const blob = await global.D1Export.buildExamDocxAsync(state.currentExam);
        global.D1Zip.downloadBlob(blob, 'De-thi-D1-' + slug + '.docx');
        setStatus('exportStatusBar', 'Đã tải tệp Word đề thi kèm 2 hình minh họa: De-thi-D1-' + slug + '.docx');
      });
    }
    if ($('btnDlExamPdf')) {
      $('btnDlExamPdf').addEventListener('click', async function () {
        try {
          setStatus('exportStatusBar', 'Đang tạo tệp PDF khổ A4…');
          const slug = global.D1Export.slugFile(state.currentExam.code);
          const blob = await global.D1Export.renderElementToPdfBlob($('examPaperSheet'));
          global.D1Zip.downloadBlob(blob, 'De-thi-D1-' + slug + '.pdf');
          setStatus('exportStatusBar', 'Đã tải PDF đề thi A4: De-thi-D1-' + slug + '.pdf');
        } catch (err) {
          setStatus('exportStatusBar', 'Không tạo được PDF tự động. Thầy có thể bấm "In đề" và chọn Lưu dưới dạng PDF.', true);
        }
      });
    }
    if ($('btnDlStarterSb3')) {
      $('btnDlStarterSb3').addEventListener('click', function () {
        const slug = global.D1Export.slugFile(state.currentExam.code);
        global.D1Zip.downloadBlob(global.D1ScratchGen.buildStarterSb3(state.currentExam), slug + '_khoi_dau.sb3');
        setStatus('exportStatusBar', 'Đã tải tệp Scratch 3 khởi đầu: ' + slug + '_khoi_dau.sb3');
      });
    }
    if ($('btnDlSprites')) {
      $('btnDlSprites').addEventListener('click', function () {
        const slug = global.D1Export.slugFile(state.currentExam.code);
        const sp3List = (state.currentExam.sprites || []).filter(function (s) { return s.needSprite3; });
        if (sp3List.length === 1) {
          const sp = sp3List[0];
          const fn = global.D1Export.slugFile(sp.name) + '.sprite3';
          global.D1Zip.downloadBlob(global.D1ScratchGen.buildSprite3(sp), fn);
          setStatus('exportStatusBar', 'Đã tải tệp nhân vật: ' + fn);
        } else {
          const bytes = global.D1Export.buildSpritesZipBytes(state.currentExam);
          global.D1Zip.downloadBlob(new Blob([bytes], { type: 'application/zip' }), slug + '_nhan_vat_sprite3.zip');
          setStatus('exportStatusBar', 'Đã tải gói các tệp nhân vật .sprite3: ' + slug + '_nhan_vat_sprite3.zip');
        }
      });
    }
    if ($('btnDlFullZip')) {
      $('btnDlFullZip').addEventListener('click', async function () {
        const unlocked = !!(global.D1Pin && global.D1Pin.isUnlocked());
        const slug = global.D1Export.slugFile(state.currentExam.code);
        setStatus('exportStatusBar', 'Đang đóng gói trọn bộ đề thi, hình minh họa và tệp Scratch…');
        const blob = await global.D1Export.buildFullPackageZipAsync(state.currentExam, unlocked);
        const fn = 'Tron-bo-D1-' + slug + (unlocked ? '-GV' : '-HS') + '.zip';
        global.D1Zip.downloadBlob(blob, fn);
        setStatus('exportStatusBar', unlocked
          ? 'Đã tải trọn bộ giáo viên (Đề Word kèm hình + .sb3 khởi đầu + .sprite3 + Minh họa SVG + Đáp án Word + .sb3 đáp án): ' + fn
          : 'Đã tải bộ học sinh (Đề Word kèm hình + .sb3 khởi đầu + .sprite3 + Minh họa SVG). Để kèm đáp án, thầy mở khóa PIN trước nhé!');
      });
    }

    // Export Answer actions (PIN protected tab)
    if ($('btnPrintAnswer')) $('btnPrintAnswer').addEventListener('click', function () { printPane('pane-answer'); });
    if ($('btnDlAnsDocx')) {
      $('btnDlAnsDocx').addEventListener('click', function () {
        const slug = global.D1Export.slugFile(state.currentExam.code);
        global.D1Zip.downloadBlob(global.D1Export.buildAnswerDocx(state.currentExam), 'Dap-an-D1-' + slug + '.docx');
        setStatus('answerStatusBar', 'Đã tải tệp Word đáp án & hướng dẫn chấm: Dap-an-D1-' + slug + '.docx');
      });
    }
    if ($('btnDlAnsPdf')) {
      $('btnDlAnsPdf').addEventListener('click', async function () {
        try {
          setStatus('answerStatusBar', 'Đang tạo tệp PDF đáp án khổ A4…');
          const slug = global.D1Export.slugFile(state.currentExam.code);
          const blob = await global.D1Export.renderElementToPdfBlob($('answerPaperSheet'));
          global.D1Zip.downloadBlob(blob, 'Dap-an-D1-' + slug + '.pdf');
          setStatus('answerStatusBar', 'Đã tải PDF đáp án A4: Dap-an-D1-' + slug + '.pdf');
        } catch (err) {
          setStatus('answerStatusBar', 'Không tạo được PDF tự động. Thầy có thể bấm "In đáp án" và chọn Lưu PDF.', true);
        }
      });
    }
    if ($('btnDlAnswerSb3')) {
      $('btnDlAnswerSb3').addEventListener('click', function () {
        const slug = global.D1Export.slugFile(state.currentExam.code);
        global.D1Zip.downloadBlob(global.D1ScratchGen.buildAnswerSb3(state.currentExam), slug + '_dap_an.sb3');
        setStatus('answerStatusBar', 'Đã tải tệp Scratch 3 đáp án mẫu: ' + slug + '_dap_an.sb3');
      });
    }

    // History controls
    if ($('historySearch')) $('historySearch').addEventListener('input', renderHistoryList);
    if ($('historyList')) {
      $('historyList').addEventListener('click', function (e) {
        const btn = e.target.closest('button[data-hact]');
        if (!btn) return;
        const act = btn.getAttribute('data-hact');
        const id = btn.getAttribute('data-hid');
        const found = global.D1History.list().find(function (x) { return x.id === id; });
        if (act === 'delete') {
          global.D1History.remove(id);
          renderHistoryList();
          showToast('Đã xóa mục khỏi lịch sử.');
        } else if (found && act === 'open-preview') {
          loadExamIntoForm(found.exam);
          switchTab('preview');
        } else if (found && act === 'open-compose') {
          loadExamIntoForm(found.exam);
          switchTab('compose');
        }
      });
    }
    if ($('btnExportHistory')) {
      $('btnExportHistory').addEventListener('click', function () {
        const json = global.D1History.exportJson();
        global.D1Zip.downloadBlob(new Blob([json], { type: 'application/json' }), 'lich-su-de-D1.json');
        showToast('Đã xuất lịch sử đề ra tệp JSON.');
      });
    }
    if ($('btnImportHistory') && $('importHistoryFile')) {
      $('btnImportHistory').addEventListener('click', function () { $('importHistoryFile').click(); });
      $('importHistoryFile').addEventListener('change', function () {
        const file = $('importHistoryFile').files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = function () {
          try {
            const res = global.D1History.importJson(reader.result);
            renderHistoryList();
            showToast('Đã nhập thêm ' + res.added + ' đề vào lịch sử (tổng ' + res.total + ' đề).');
          } catch (err) {
            showToast('Tệp JSON không hợp lệ: ' + err.message);
          }
          $('importHistoryFile').value = '';
        };
        reader.readAsText(file, 'utf-8');
      });
    }
    if ($('btnClearHistory')) {
      $('btnClearHistory').addEventListener('click', function () {
        global.D1History.clear();
        renderHistoryList();
        showToast('Đã xóa toàn bộ lịch sử đề trên máy.');
      });
    }
  }

  global.D1App = {
    state: state,
    showToast: showToast,
    applyTheme: applyTheme,
    requirePin: requirePin,
    openApp: openApp,
    switchTab: switchTab,
    updateLockUI: updateLockUI,
    loadExamIntoForm: loadExamIntoForm,
    syncFormToCurrentExam: syncFormToCurrentExam,
    pickRandomExam: pickRandomExam,
    balanceRubricTo10: balanceRubricTo10
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initApp);
  } else {
    initApp();
  }
})(window);
