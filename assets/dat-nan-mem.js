(() => {
  'use strict';
  const palettes = [
    ['mac-dinh', 'Đất Nặn Mềm · Mặc định', '#eef3fa', '#0b5ed7'],
    ['hong-phan', 'Hồng Phấn · Oải Hương', '#eee0ea', '#7c4a86'],
    ['xi-mang', 'Xi Măng · Cam Đất', '#e2e1dc', '#b05327'],
    ['bac-ha', 'Bạc Hà · Ngọc Lục', '#ddefe2', '#0e7569'],
    ['ca-phe', 'Cà Phê · Mật Ong', '#ecd9bd', '#7c4a21'],
    ['kinh-long', 'Kính Lỏng Ánh Sao', '#eef3f9', '#0071e3'],
    ['xanh-fluent', 'Xanh Fluent Windows', '#f3f3f3', '#0067C0'],
    ['bac-sang', 'Bạc Sáng macOS', '#ececee', '#0e7c74'],
    ['hoang-hon', 'Hoàng Hôn Cam Đào', '#fdeedd', '#d95f33'],
    ['bien-ngoc', 'Biển Ngọc San Hô', '#dcf2ef', '#0e7c86'],
    ['sao-dem', 'Bầu Trời Sao Đêm', '#e6e9f8', '#46549e'],
    ['lua-vang', 'Cánh Đồng Lúa Vàng', '#f8edd0', '#a8741a'],
    ['dom-dom', 'Đom Đóm Đêm Hè', '#e4f0e6', '#4a7d3a'],
    ['ca-koi', 'Cá Koi Bơi Lội', '#dff2f0', '#d95f26'],
    ['vuon-buom', 'Vườn Bướm Bay', '#fdeef6', '#c2438f'],
    ['dieu-bay', 'Diều Bay Trời Xanh', '#e2f1fd', '#1c74c4'],
    ['lua-trai', 'Lửa Trại Ấm Áp', '#f7ead9', '#c2531d'],
    ['day-dai-duong', 'Đáy Đại Dương', '#e4f2f5', '#0b6e8c'],
  ];
  const root = document.documentElement;
  const key = document.currentScript.dataset.storage;
  try {
    const saved = localStorage.getItem(key);
    if (palettes.some(([id]) => id === saved)) root.dataset.palette = saved;
  } catch { /* Vẫn dùng được khi trình duyệt chặn lưu. */ }

  document.addEventListener('DOMContentLoaded', () => {
    const meta = document.querySelector('meta[name="theme-color"]');
    const dialog = document.createElement('dialog');
    dialog.className = 'palette-dialog';
    dialog.setAttribute('aria-labelledby', 'palette-heading');
    dialog.innerHTML = `
      <header><h2 id="palette-heading">Chủ đề</h2>
        <button type="button" aria-label="Đóng">
          <svg class="ic" viewBox="0 0 24 24"><path d="M6 6l12 12M6 18L18 6"/></svg>
        </button>
      </header>
      <div class="palette-list"></div>`;
    document.body.append(dialog);
    dialog.querySelector('button').onclick = () => dialog.close();
    dialog.onclick = e => { if (e.target === dialog) dialog.close(); };

    const list = dialog.querySelector('.palette-list');
    for (const [id, name, bg, accent] of palettes) {
      const item = document.createElement('button');
      item.type = 'button';
      item.dataset.choice = id;
      item.textContent = name;
      item.style.setProperty('--sample-bg', bg);
      item.style.setProperty('--sample-color', accent);
      item.onclick = () => {
        root.dataset.palette = id;
        try { localStorage.setItem(key, id); } catch { /* Chỉ dùng trong trang hiện tại. */ }
        dialog.close();
      };
      list.append(item);
    }
    const modes = [
      { id:'auto', label:'Tự động', icon:'<circle cx="12" cy="12" r="9"/><path fill="currentColor" stroke="none" d="M12 3a9 9 0 0 0 0 18Z"/>' },
      { id:'light', label:'Sáng', icon:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>' },
      { id:'dark', label:'Tối', icon:'<path d="M20.8 14.1A9 9 0 0 1 9.9 3.2a9 9 0 1 0 10.9 10.9Z"/>' }
    ];
    const controls = document.querySelectorAll('.theme-cycle');
    const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');

    function showMode(control, mode, next) {
      if (control.dataset.mode === mode.id) return;
      const label = `Giao diện: ${mode.label}. Bấm để chuyển sang ${next.label}`;
      control.title = label;
      control.setAttribute('aria-label', label);
      control.dataset.mode = mode.id;
      // M1 lưu nhãn tiếng Việt, Bảng A lưu mã auto/light/dark.
      control.dataset.nextLabel = next.label;
      control.dataset.nextTheme = next.id;

      const previous = control.querySelector('svg');
      control.innerHTML = `<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><g>${mode.icon}</g></svg>`;
      if (!previous || reduceMotion.matches || !control.animate || !control.offsetWidth) return;

      // Chỉ giữ một biểu tượng cũ, kể cả khi bấm liên tục.
      const current = control.firstElementChild;
      control.append(previous);
      const timing = {duration:350, easing:'cubic-bezier(.22,.7,.3,1)'};
      // Giữ cảm giác lún khi nhấn Enter hoặc chạm rất nhanh. Bóng nằm trên lớp tĩnh.
      const press = document.createElement('span');
      press.className = 'theme-press';
      control.prepend(press);
      press.animate({opacity:[1, 0]}, timing).onfinish = () => press.remove();

      const exit = previous.animate([
        {transform:'translateX(0)', opacity:1},
        {transform:'translateX(-24px)', opacity:0}
      ], {...timing, fill:'forwards'});
      exit.onfinish = () => previous.remove();
      current.animate([
        {transform:'translateX(24px)', opacity:0},
        {transform:'translateX(0)', opacity:1}
      ], timing);
      const turns = mode.id === 'light' ? [-90, 0] : mode.id === 'dark' ? [-20, 14, -6, 0] : [-180, 0];
      current.querySelector('g').animate(turns.map(angle => ({transform:`rotate(${angle}deg)`})), timing);
      if (mode.id === 'light') {
        current.querySelector('path').animate({transform:['scale(1)', 'scale(1.14)', 'scale(1)']}, timing);
      }
    }

    for (const control of controls) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'palette-button';
      button.setAttribute('aria-haspopup', 'dialog');
      button.innerHTML = `<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">
        <path d="M12 3a9 9 0 1 0 0 18c4 0-1-6 4-6h2c6 0 3-12-6-12Z"/>
        <circle cx="7.5" cy="11" r="1"/><circle cx="12" cy="7.5" r="1"/><circle cx="16.5" cy="10" r="1"/>
      </svg>Chủ đề`;
      button.onclick = () => {
        dialog.showModal();
        list.querySelector('[aria-pressed=true]').focus();
      };
      control.before(button);
    }
    function sync() {
      const pref = root.dataset.themePref;
      const index = Math.max(0, modes.findIndex(mode => mode.id === pref || mode.label === pref));
      for (const control of controls) showMode(control, modes[index], modes[(index + 1) % modes.length]);
      meta.content = getComputedStyle(root).getPropertyValue('--bg').trim();
      for (const item of list.children) {
        item.setAttribute('aria-pressed', item.dataset.choice === root.dataset.palette);
      }
    }
    new MutationObserver(sync).observe(root, {attributeFilter:['data-theme', 'data-theme-pref', 'data-palette']});
    sync();
  });
})();
