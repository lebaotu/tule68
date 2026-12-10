/* ===== Bộ giải mã & sinh test dài xác định phía trình duyệt (khớp 100% scripts/testgen.py) ===== */
(function (global) {
  'use strict';

  const THTTestGen = {};

  function decodeCol(cs) {
    const k = cs.k;
    const n = cs.n;
    const out = new Array(n);
    if (k === 'arith') {
      if (typeof cs.s === 'string' || typeof cs.d === 'string') {
        const s = BigInt(cs.s), d = BigInt(cs.d);
        if (d === 0n) {
          const sv = typeof cs.s === 'string' ? cs.s : s.toString();
          for (let i = 0; i < n; i++) out[i] = sv;
        } else {
          for (let i = 0; i < n; i++) out[i] = (s + BigInt(i) * d).toString();
        }
        return out;
      }
      const s = cs.s, d = cs.d;
      for (let i = 0; i < n; i++) out[i] = String(s + i * d);
      return out;
    }
    if (k === 'cyc_num') {
      const p = cs.p, pl = p.length;
      for (let i = 0; i < n; i++) out[i] = String(p[i % pl]);
      return out;
    }
    if (k === 'mod') {
      if (typeof cs.b === 'string' || typeof cs.d === 'string' || typeof cs.m === 'string' || typeof cs.o === 'string') {
        const b = BigInt(cs.b), d = BigInt(cs.d), m = BigInt(cs.m), o = BigInt(cs.o);
        for (let i = 0; i < n; i++) out[i] = (((b + BigInt(i) * d) % m) + o).toString();
        return out;
      }
      const b = cs.b, d = cs.d, m = cs.m, o = cs.o;
      for (let i = 0; i < n; i++) out[i] = String(((b + i * d) % m) + o);
      return out;
    }
    throw new Error('Không hỗ trợ quy tắc sinh cột: ' + k);
  }

  async function gunzipBase64(b64) {
    const bin = atob(b64);
    const bytes = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    if (typeof DecompressionStream === 'function') {
      const ds = new DecompressionStream('gzip');
      const w = ds.writable.getWriter();
      w.write(bytes);
      w.close();
      const buf = await new Response(ds.readable).arrayBuffer();
      return new TextDecoder('utf-8').decode(buf);
    }
    throw new Error('Trình duyệt không hỗ trợ DecompressionStream để giải nén bộ test.');
  }

  THTTestGen.materializeInput = async function (val) {
    if (typeof val === 'string') return val;
    if (!val || typeof val !== 'object') return '';
    const gen = val.gen;
    if (gen === 'lines') {
      const parts = val.lines.map(function (item) {
        if (typeof item === 'string') return item;
        if (item.k === 'rep') return item.u.repeat(item.c);
        return decodeCol(item).join(' ');
      });
      return parts.join('\n');
    }
    if (gen === 'rows') {
      const n = val.n;
      const cols = val.cols.map(decodeCol);
      const out = new Array(n + 1);
      out[0] = val.head;
      for (let i = 0; i < n; i++) {
        const row = [];
        for (let ci = 0; ci < cols.length; ci++) row.push(cols[ci][i]);
        out[i + 1] = row.join(' ');
      }
      return out.join('\n');
    }
    if (gen === 'lcg') {
      const n = val.n;
      const useBig = typeof val.lo === 'string' || typeof val.hi === 'string';
      const lo = useBig ? BigInt(val.lo) : val.lo;
      const hi = useBig ? BigInt(val.hi) : val.hi;
      const span = useBig ? (hi - lo + 1n) : (hi - lo + 1);
      let a = (val.seed || 1) >>> 0;
      const nums = new Array(n);
      for (let i = 0; i < n; i++) {
        a = (a + 0x6d2b79f5) >>> 0;
        let t = Math.imul(a ^ (a >>> 15), a | 1) >>> 0;
        t = (t ^ (t + Math.imul(t ^ (t >>> 7), t | 61))) >>> 0;
        const r = ((t ^ (t >>> 14)) >>> 0);
        nums[i] = useBig ? (lo + (BigInt(r) % span)).toString() : String(lo + (r % span));
      }
      return (val.head || '') + nums.join(val.sep != null ? val.sep : ' ');
    }
    if (gen === 'gz') {
      return await gunzipBase64(val.b64);
    }
    throw new Error('Không hỗ trợ bộ sinh test: ' + gen);
  };

  THTTestGen.previewInput = function (val) {
    if (typeof val === 'string') {
      return val.length > 160 ? val.slice(0, 160) + '...' : val;
    }
    if (!val || typeof val !== 'object') return '';
    if (val.gen === 'lines') {
      const head = typeof val.lines[0] === 'string' ? val.lines[0] : '';
      return (head ? head + ' · ' : '') + '[Sinh tự động khi chấm/tải test]';
    }
    if (val.gen === 'rows') {
      return val.head + ' dòng · [Sinh tự động ' + val.n + ' dòng khi chấm/tải test]';
    }
    if (val.gen === 'lcg') {
      return '[Sinh tự động ' + val.n + ' số (seed=' + (val.seed || 1) + ')]';
    }
    if (val.gen === 'gz') {
      return '[Bộ test dài nén gọn – tự giải nén khi chấm/tải]';
    }
    return '[Test sinh tự động]';
  };

  THTTestGen.materializeTests = async function (tests) {
    const out = [];
    for (let i = 0; i < tests.length; i++) {
      const t = tests[i];
      const inp = await THTTestGen.materializeInput(t.input);
      out.push({ input: inp, output: t.output, subtest: t.subtest || (i < 4 ? 1 : 2) });
    }
    return out;
  };

  global.THTTestGen = THTTestGen;
})(typeof window !== 'undefined' ? window : globalThis);
