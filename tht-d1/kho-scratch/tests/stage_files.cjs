const fs = require('node:fs'),
  vm = require('node:vm');
const load = (f) => vm.runInThisContext(fs.readFileSync(f, 'utf8'), { filename: f });
for (const f of [
  'zip.js',
  'generator.js',
  'do-hoa/pixar3d/vat-the/index.js',
  'art.js',
  'catalog.js',
  'criteria.js',
])
  load(f);
const picks = Array.from(upgraded).map((id) => catalog.find((p) => p.id === id));
for (const p of picks) {
  load('data/' + p.id + '.js');
  const [chars, bg] = pixarArt[p.id];
  load('do-hoa/pixar3d/phong-nen/' + bg + '.js');
  for (const name of chars) if (!objects[name]) load('do-hoa/pixar3d/nhan-vat/' + name + '.js');
  if (!pixarReady(p)) throw Error(p.id);
}
for (const p of picks) {
  const modes = ['S002', 'S059', 'S305'].includes(p.id) ? [0] : p.id === 'S152' ? [0, 1] : [1];
  for (const mode of modes)
    fs.writeFileSync(require('node:path').join(process.argv[2], fileName(p, mode)), pack(p, mode));
}
