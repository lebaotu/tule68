/* Temporary public design-review mode. Personal workspace remains independently PIN-gated.
 * Guest namespace is fixed and separate; never import personal data into it.
 * Remove this script / revert the small adapters after review.
 */
(function (global) {
  'use strict';
  const guest = new URLSearchParams(global.location.search).get('personal') !== '1';
  const prefix = 'tule68-preview-v1:';
  const key = name => guest ? prefix + name : name;
  function link(personal) {
    const url = new URL(global.location.href);
    if (personal) url.searchParams.set('personal', '1');
    else url.searchParams.delete('personal');
    url.hash = '';
    return url.href;
  }
  function note(text, personal) {
    const box = document.createElement('div');
    box.className = 'tule-preview-note';
    box.setAttribute('role', 'note');
    box.style.cssText = 'margin:12px auto;padding:12px 16px;max-width:720px;border:1px solid currentColor;border-radius:12px;line-height:1.5;font-size:0.9rem;text-align:center';
    const message = document.createElement('span');
    message.textContent = text + ' ';
    const a = document.createElement('a');
    a.href = link(personal);
    a.textContent = personal ? 'Hồ sơ cá nhân (PIN) →' : 'Trải nghiệm không mã →';
    a.style.cssText = 'color:inherit;font-weight:700;text-decoration:underline';
    box.append(message, a);
    return box;
  }
  function hideSync() {
    if (!guest) return;
    const card = document.getElementById('syncCard');
    if (!card || card.dataset.previewHidden) return;
    card.dataset.previewHidden = 'true';
    card.hidden = true;
    card.inert = true;
    card.style.setProperty('display', 'none', 'important');
    card.querySelectorAll('input,button,select,textarea').forEach(el => {
      if (el.tagName === 'INPUT') el.value = '';
      el.disabled = true;
    });
    card.after(note('Đồng bộ cá nhân không khả dụng trong bản xem thử.', true));
  }
  global.THTPreview = Object.freeze({guest, key, hideSync});
  document.addEventListener('DOMContentLoaded', () => {
    const btn = document.getElementById('btnStartApp') || document.querySelector('[data-go="compose"]');
    const message = guest
      ? 'Bản xem thử không mã · dữ liệu thử lưu riêng; không nhập dữ liệu cá nhân.'
      : 'Hồ sơ cá nhân được bảo vệ bằng PIN.';
    if (btn) {
      const actions = btn.closest('.w-actions') || btn.parentElement;
      if (actions) actions.after(note(message, guest));
    }
    hideSync();
  }, {once:true});
})(window);
