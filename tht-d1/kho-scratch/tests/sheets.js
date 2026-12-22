// Mỗi lô in mười bài, ngắt trang giữa các phiếu để phát hiện phiếu tràn.
async function sheets(group, theme) {
  document.querySelector('#segTheme [data-v="' + theme + '"]').click();
  if (document.documentElement.dataset.theme !== theme) throw Error(theme);
  const list = catalog.filter((p) => p.index === group);
  await Promise.all(list.map(ensure));
  const paper = document.querySelector('#paper');
  paper.innerHTML = list
    .flatMap((p) =>
      [false, true].map(
        (teacher) =>
          '<section style="break-before:page">' + worksheet(p, lessons[p.id], teacher) + '</section>',
      ),
    )
    .join('');
  paper.firstChild.style.breakBefore = 'auto';
  await document.fonts.ready;
  await Promise.all(
    [...paper.querySelectorAll('svg image')].map((el) => {
      const img = new Image();
      img.src = el.getAttribute('href');
      return img.decode();
    }),
  );
  return list.map((p) => p.id);
}
