/* ===== Bộ điều khiển chính ứng dụng Soạn đề Tin học trẻ Bảng D1 ===== */
(function (global) {
  'use strict';

  const LS_THEME = 'tht-d1-theme';
  const $ = function (id) { return document.getElementById(id); };

  const state = {
    themePref: 'auto',
    activeTab: 'bank',
    currentExam: null,
    pendingPinAction: null
  };

  /* ===== THÔNG BÁO TOAST ===== */
  let toastTimer = null;
  function showToast(msg) {
    const el = $('toast');
    if (!el) return;
    el.textContent = msg;
    el.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.hidden = true; }, 3200);
  }

  /* ===== GIAO DIỆN SÁNG / TỐI / TỰ ĐỘNG ===== */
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
    const next = order[(order.indexOf(state.themePref) + 1) % order.length];
    applyTheme(next);
  }

  /* ===== CỔNG PIN ===== */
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
    if (typeof global.D1RenderTab === 'function') {
      global.D1RenderTab(tab);
    }
  }

  function initFrame() {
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

    document.querySelectorAll('.theme-btn').forEach(function (btn) {
      btn.addEventListener('click', cycleTheme);
    });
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
          showToast('Đã khóa lại ứng dụng.');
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

    const btnStart = $('btnStartApp');
    if (btnStart) {
      btnStart.addEventListener('click', function () {
        requirePin(function () {
          updateLockUI();
          openApp('compose');
        });
      });
    }

    const btnPublic = $('btnPublicBank');
    if (btnPublic) {
      btnPublic.addEventListener('click', function () {
        openApp('bank');
      });
    }

    const btnBack = $('btnBackWelcome');
    if (btnBack) {
      btnBack.addEventListener('click', function (e) {
        e.preventDefault();
        showWelcome();
      });
    }

    document.querySelectorAll('#navTabs button[data-tab]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        switchTab(btn.getAttribute('data-tab'));
      });
    });

    const pinClose = $('pinClose');
    if (pinClose) {
      pinClose.addEventListener('click', function () {
        const dlg = $('pinDialog');
        state.pendingPinAction = null;
        if (dlg) dlg.close();
      });
    }

    const pinForm = $('pinForm');
    if (pinForm) {
      pinForm.addEventListener('submit', async function (e) {
        e.preventDefault();
        const inp = $('pinInput');
        const notice = $('pinNotice');
        const res = await global.D1Pin.verify(inp ? inp.value : '');
        if (res.ok) {
          const dlg = $('pinDialog');
          if (dlg) dlg.close();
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

    // Thống kê trên màn chào
    const countEl = $('statBankCount');
    if (countEl && Array.isArray(global.D1_BANK) && global.D1_BANK.length) {
      countEl.textContent = String(global.D1_BANK.length);
    }
  }

  global.D1App = {
    state: state,
    showToast: showToast,
    applyTheme: applyTheme,
    requirePin: requirePin,
    openApp: openApp,
    switchTab: switchTab,
    updateLockUI: updateLockUI
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initFrame);
  } else {
    initFrame();
  }
})(window);
