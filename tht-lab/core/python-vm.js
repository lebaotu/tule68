/*
 * Xưởng Gỡ Lỗi — Lõi thực thi tập con Python tiểu học có giới hạn (Bounded Elementary Python VM).
 * Không dùng eval/Function, không mạng, có giới hạn cú pháp, số bước và thời gian.
 * Lưu ý minh bạch: Đây là trình thông dịch mô phỏng tập con Python cơ bản (Tin học trẻ Bảng A),
 * không phải trình thông dịch CPython đầy đủ.
 */
(function (global) {
  'use strict';

  const LIMITS = {
    MAX_LINES: 30,
    MAX_CHARS: 2000,
    MAX_STEPS: 240,
    MAX_LOOP_ITERS: 180,
    MAX_MS: 120,
    MAX_STR_LEN: 200,
    MAX_ABS_INT: 1e12,
    MAX_EXP: 30
  };

  const FORBIDDEN_PATTERNS = [
    { re: /\bimport\b/, msg: 'Python tiểu học trong Xưởng không dùng lệnh import.' },
    { re: /\bfrom\b/, msg: 'Python tiểu học trong Xưởng không dùng lệnh from ... import.' },
    { re: /\bsys\b|\bstdin\b|\bstdout\b/, msg: 'Không dùng sys, stdin hoặc stdout. Hãy dùng input() và print().' },
    { re: /\b(open|exec|eval|compile|globals|locals|getattr|setattr|delattr|__import__)\b/, msg: 'Lệnh này nằm ngoài tập cú pháp Python tiểu học được phép.' },
    { re: /__/, msg: 'Không dùng thuộc tính đặc biệt bắt đầu bằng hai dấu gạch dưới (__).' },
    { re: /\b(def|class|lambda|try|except|finally|with|yield|async|await|global|nonlocal)\b/, msg: 'Xưởng Gỡ Lỗi hỗ trợ cú pháp cơ bản: input(), int(), split(), print(), if/elif/else, for/while.' }
  ];

  class PyError extends Error {
    constructor(message, line = 0, type = 'RuntimeError') {
      super(message);
      this.line = line;
      this.type = type;
    }
  }

  function isIdentStart(ch) {
    return /[A-Za-z_]/.test(ch);
  }
  function isIdentPart(ch) {
    return /[A-Za-z0-9_]/.test(ch);
  }

  function tokenizeLine(raw, lineNo) {
    const tokens = [];
    let i = 0;
    const n = raw.length;
    while (i < n) {
      const ch = raw[i];
      if (ch === ' ' || ch === '\t' || ch === '\r') {
        i++;
        continue;
      }
      if (ch === '#') break;
      if (ch === "'" || ch === '"') {
        const quote = ch;
        let str = '';
        i++;
        let closed = false;
        while (i < n) {
          if (raw[i] === '\\' && i + 1 < n) {
            const nxt = raw[i + 1];
            if (nxt === 'n') str += '\n';
            else if (nxt === 't') str += '\t';
            else str += nxt;
            i += 2;
            continue;
          }
          if (raw[i] === quote) {
            closed = true;
            i++;
            break;
          }
          str += raw[i++];
        }
        if (!closed) {
          throw new PyError(`Dòng ${lineNo + 1}: Thiếu dấu đóng nháy ${quote} cho xâu ký tự.`, lineNo, 'SyntaxError');
        }
        tokens.push({ type: 'STR', value: str });
        continue;
      }
      if (/[0-9]/.test(ch)) {
        let num = '';
        let dots = 0;
        while (i < n && /[0-9.]/.test(raw[i])) {
          if (raw[i] === '.') dots++;
          num += raw[i++];
        }
        if (dots > 1) {
          throw new PyError(`Dòng ${lineNo + 1}: Số "${num}" không hợp lệ.`, lineNo, 'SyntaxError');
        }
        tokens.push({ type: 'NUM', value: dots ? Number(num) : parseInt(num, 10) });
        continue;
      }
      if (isIdentStart(ch)) {
        let id = '';
        while (i < n && isIdentPart(raw[i])) id += raw[i++];
        const kw = new Set(['if', 'elif', 'else', 'for', 'in', 'while', 'and', 'or', 'not', 'True', 'False', 'pass', 'break', 'continue']);
        tokens.push({ type: kw.has(id) ? 'KW' : 'ID', value: id });
        continue;
      }
      const two = raw.slice(i, i + 2);
      if (['==', '!=', '<=', '>=', '//', '**', '+=', '-=', '*='].includes(two)) {
        tokens.push({ type: 'OP', value: two });
        i += 2;
        continue;
      }
      if ('+-*/%<>()[]=,:'.includes(ch) || ch === '.') {
        tokens.push({ type: 'OP', value: ch });
        i++;
        continue;
      }
      throw new PyError(`Dòng ${lineNo + 1}: Ký tự "${ch}" không hợp lệ trong Python tiểu học.`, lineNo, 'SyntaxError');
    }
    return tokens;
  }

  function stripCommentAndCheckForbidden(code) {
    if (typeof code !== 'string') {
      throw new PyError('Mã nguồn không hợp lệ.', 0, 'SyntaxError');
    }
    if (code.length > LIMITS.MAX_CHARS) {
      throw new PyError(`Mã nguồn quá dài (tối đa ${LIMITS.MAX_CHARS} ký tự).`, 0, 'LimitError');
    }
    const rawLines = code.replace(/\r\n/g, '\n').split('\n');
    if (rawLines.length > LIMITS.MAX_LINES) {
      throw new PyError(`Mã nguồn vượt quá ${LIMITS.MAX_LINES} dòng cho phép.`, LIMITS.MAX_LINES - 1, 'LimitError');
    }
    const cleaned = [];
    for (let idx = 0; idx < rawLines.length; idx++) {
      const raw = rawLines[idx];
      if (raw.includes('\t')) {
        // Convert leading tabs safely to 4 spaces so students on tablets aren't stuck
        rawLines[idx] = raw.replace(/\t/g, '    ');
      }
      const lineStr = rawLines[idx];
      // Strip string literals & comments before keyword guard
      const outsideStr = lineStr.replace(/'(?:\\.|[^'\\])*'|"(?:\\.|[^"\\])*"/g, '""').replace(/#.*$/, '');
      for (const rule of FORBIDDEN_PATTERNS) {
        if (rule.re.test(outsideStr)) {
          throw new PyError(`Dòng ${idx + 1}: ${rule.msg}`, idx, 'PolicyError');
        }
      }
      const trimmed = outsideStr.trim();
      if (!trimmed) continue;
      const indent = lineStr.match(/^ */)[0].length;
      const tokens = tokenizeLine(lineStr, idx);
      if (tokens.length > 0) {
        cleaned.push({ line: idx, indent, tokens, raw: lineStr });
      }
    }
    return cleaned;
  }

  function createExprParser(tokens, lineNo) {
    let pos = 0;
    const peek = (off = 0) => tokens[pos + off] || null;
    const next = () => tokens[pos++] || null;
    const match = (type, value) => {
      const t = peek();
      if (t && t.type === type && (value === undefined || t.value === value)) {
        pos++;
        return t;
      }
      return null;
    };
    const expect = (type, value, errMsg) => {
      const t = match(type, value);
      if (!t) {
        throw new PyError(`Dòng ${lineNo + 1}: ${errMsg || `Thiếu "${value}"`}`, lineNo, 'SyntaxError');
      }
      return t;
    };

    function parseExpr() {
      return parseOr();
    }

    function parseOr() {
      let left = parseAnd();
      while (match('KW', 'or')) {
        const right = parseAnd();
        left = { kind: 'BoolOp', op: 'or', left, right, line: lineNo };
      }
      return left;
    }

    function parseAnd() {
      let left = parseNot();
      while (match('KW', 'and')) {
        const right = parseNot();
        left = { kind: 'BoolOp', op: 'and', left, right, line: lineNo };
      }
      return left;
    }

    function parseNot() {
      if (match('KW', 'not')) {
        return { kind: 'UnaryOp', op: 'not', arg: parseNot(), line: lineNo };
      }
      return parseCompare();
    }

    function parseCompare() {
      let left = parseAdd();
      const ops = [];
      const comparators = [];
      while (true) {
        const t = peek();
        if (t && t.type === 'OP' && ['==', '!=', '<', '<=', '>', '>='].includes(t.value)) {
          ops.push(next().value);
          comparators.push(parseAdd());
        } else if (t && t.type === 'KW' && t.value === 'in') {
          next();
          ops.push('in');
          comparators.push(parseAdd());
        } else if (t && t.type === 'KW' && t.value === 'not' && peek(1) && peek(1).type === 'KW' && peek(1).value === 'in') {
          next();
          next();
          ops.push('not in');
          comparators.push(parseAdd());
        } else {
          break;
        }
      }
      if (ops.length === 0) return left;
      return { kind: 'Compare', left, ops, comparators, line: lineNo };
    }

    function parseAdd() {
      let left = parseMul();
      while (peek() && peek().type === 'OP' && (peek().value === '+' || peek().value === '-')) {
        const op = next().value;
        left = { kind: 'BinOp', op, left, right: parseMul(), line: lineNo };
      }
      return left;
    }

    function parseMul() {
      let left = parseUnary();
      while (peek() && peek().type === 'OP' && ['*', '/', '//', '%'].includes(peek().value)) {
        const op = next().value;
        left = { kind: 'BinOp', op, left, right: parseUnary(), line: lineNo };
      }
      return left;
    }

    function parseUnary() {
      if (peek() && peek().type === 'OP' && (peek().value === '-' || peek().value === '+')) {
        const op = next().value;
        return { kind: 'UnaryOp', op, arg: parseUnary(), line: lineNo };
      }
      return parsePow();
    }

    function parsePow() {
      let base = parsePostfix();
      if (match('OP', '**')) {
        const exp = parseUnary();
        return { kind: 'BinOp', op: '**', left: base, right: exp, line: lineNo };
      }
      return base;
    }

    function parsePostfix() {
      let node = parsePrimary();
      while (peek()) {
        if (match('OP', '(')) {
          const args = [];
          if (!match('OP', ')')) {
            do {
              args.push(parseExpr());
            } while (match('OP', ','));
            expect('OP', ')', 'Thiếu dấu ngoặc đóng ")".');
          }
          node = { kind: 'Call', callee: node, args, line: lineNo };
        } else if (match('OP', '.')) {
          const attr = expect('ID', undefined, 'Thiếu tên phương thức sau dấu chấm.');
          node = { kind: 'Attr', object: node, attr: attr.value, line: lineNo };
        } else if (match('OP', '[')) {
          const index = parseExpr();
          expect('OP', ']', 'Thiếu dấu ngoặc vuông đóng "]".');
          node = { kind: 'Index', object: node, index, line: lineNo };
        } else {
          break;
        }
      }
      return node;
    }

    function parsePrimary() {
      const t = peek();
      if (!t) throw new PyError(`Dòng ${lineNo + 1}: Biểu thức chưa hoàn chỉnh.`, lineNo, 'SyntaxError');
      if (t.type === 'NUM') {
        next();
        return { kind: 'Literal', value: t.value, line: lineNo };
      }
      if (t.type === 'STR') {
        next();
        return { kind: 'Literal', value: t.value, line: lineNo };
      }
      if (t.type === 'KW' && (t.value === 'True' || t.value === 'False')) {
        next();
        return { kind: 'Literal', value: t.value === 'True', line: lineNo };
      }
      if (t.type === 'ID') {
        next();
        return { kind: 'Name', id: t.value, line: lineNo };
      }
      if (match('OP', '(')) {
        const inner = parseExpr();
        expect('OP', ')', 'Thiếu dấu ngoặc đóng ")".');
        return inner;
      }
      if (match('OP', '[')) {
        const items = [];
        if (!match('OP', ']')) {
          do {
            items.push(parseExpr());
          } while (match('OP', ','));
          expect('OP', ']', 'Thiếu dấu ngoặc vuông đóng "]".');
        }
        return { kind: 'List', items, line: lineNo };
      }
      throw new PyError(`Dòng ${lineNo + 1}: Không hiểu "${t.value}" trong biểu thức.`, lineNo, 'SyntaxError');
    }

    return {
      parseExpr,
      parseTupleOrExpr() {
        const first = parseExpr();
        if (!match('OP', ',')) return first;
        const items = [first];
        if (peek()) {
          do {
            items.push(parseExpr());
          } while (match('OP', ','));
        }
        return { kind: 'Tuple', items, line: lineNo };
      },
      ensureEnd() {
        if (pos < tokens.length) {
          throw new PyError(`Dòng ${lineNo + 1}: Dư phần "${tokens[pos].value}" ở cuối dòng.`, lineNo, 'SyntaxError');
        }
      }
    };
  }

  function parseBlock(lines, startIdx, expectedIndent) {
    const body = [];
    let i = startIdx;
    while (i < lines.length) {
      const cur = lines[i];
      if (cur.indent < expectedIndent) break;
      if (cur.indent > expectedIndent) {
        throw new PyError(`Dòng ${cur.line + 1}: Thụt lề không khớp (dư khoảng trắng đầu dòng).`, cur.line, 'IndentationError');
      }
      const toks = cur.tokens;
      const first = toks[0];

      // if / elif / else
      if (first.type === 'KW' && first.value === 'if') {
        if (toks[toks.length - 1].type !== 'OP' || toks[toks.length - 1].value !== ':') {
          throw new PyError(`Dòng ${cur.line + 1}: Lệnh if cần có dấu hai chấm ":" ở cuối dòng.`, cur.line, 'SyntaxError');
        }
        const condTokens = toks.slice(1, -1);
        const ep = createExprParser(condTokens, cur.line);
        const test = ep.parseExpr();
        ep.ensureEnd();
        i++;
        if (i >= lines.length || lines[i].indent <= expectedIndent) {
          throw new PyError(`Dòng ${cur.line + 1}: Sau lệnh if phải có ít nhất một lệnh thụt lề bên trong.`, cur.line, 'IndentationError');
        }
        const thenRes = parseBlock(lines, i, lines[i].indent);
        i = thenRes.nextIndex;
        const branches = [{ test, body: thenRes.body, line: cur.line }];
        let elseBody = [];
        while (i < lines.length && lines[i].indent === expectedIndent && lines[i].tokens[0].type === 'KW' && lines[i].tokens[0].value === 'elif') {
          const eCur = lines[i];
          const eToks = eCur.tokens;
          if (eToks[eToks.length - 1].value !== ':') {
            throw new PyError(`Dòng ${eCur.line + 1}: Lệnh elif cần có dấu hai chấm ":".`, eCur.line, 'SyntaxError');
          }
          const eep = createExprParser(eToks.slice(1, -1), eCur.line);
          const eTest = eep.parseExpr();
          eep.ensureEnd();
          i++;
          if (i >= lines.length || lines[i].indent <= expectedIndent) {
            throw new PyError(`Dòng ${eCur.line + 1}: Sau lệnh elif phải có lệnh thụt lề bên trong.`, eCur.line, 'IndentationError');
          }
          const bRes = parseBlock(lines, i, lines[i].indent);
          i = bRes.nextIndex;
          branches.push({ test: eTest, body: bRes.body, line: eCur.line });
        }
        if (i < lines.length && lines[i].indent === expectedIndent && lines[i].tokens[0].type === 'KW' && lines[i].tokens[0].value === 'else') {
          const elseLine = lines[i];
          if (elseLine.tokens.length !== 2 || elseLine.tokens[1].value !== ':') {
            throw new PyError(`Dòng ${elseLine.line + 1}: Lệnh else phải viết là "else:".`, elseLine.line, 'SyntaxError');
          }
          i++;
          if (i >= lines.length || lines[i].indent <= expectedIndent) {
            throw new PyError(`Dòng ${elseLine.line + 1}: Sau lệnh else phải có lệnh thụt lề bên trong.`, elseLine.line, 'IndentationError');
          }
          const elRes = parseBlock(lines, i, lines[i].indent);
          i = elRes.nextIndex;
          elseBody = elRes.body;
        }
        body.push({ kind: 'If', branches, elseBody, line: cur.line });
        continue;
      }

      if (first.type === 'KW' && (first.value === 'elif' || first.value === 'else')) {
        throw new PyError(`Dòng ${cur.line + 1}: Lệnh "${first.value}" phải đi ngay sau một lệnh if cùng mức thụt lề.`, cur.line, 'SyntaxError');
      }

      // for var in iter:
      if (first.type === 'KW' && first.value === 'for') {
        if (toks[toks.length - 1].value !== ':') {
          throw new PyError(`Dòng ${cur.line + 1}: Lệnh for cần có dấu hai chấm ":" ở cuối dòng.`, cur.line, 'SyntaxError');
        }
        if (toks.length < 5 || toks[1].type !== 'ID' || toks[2].type !== 'KW' || toks[2].value !== 'in') {
          throw new PyError(`Dòng ${cur.line + 1}: Cú pháp vòng lặp phải có dạng "for i in ...:".`, cur.line, 'SyntaxError');
        }
        const target = toks[1].value;
        const ep = createExprParser(toks.slice(3, -1), cur.line);
        const iter = ep.parseExpr();
        ep.ensureEnd();
        i++;
        if (i >= lines.length || lines[i].indent <= expectedIndent) {
          throw new PyError(`Dòng ${cur.line + 1}: Sau lệnh for phải có ít nhất một lệnh thụt lề bên trong.`, cur.line, 'IndentationError');
        }
        const bRes = parseBlock(lines, i, lines[i].indent);
        i = bRes.nextIndex;
        body.push({ kind: 'For', target, iter, body: bRes.body, line: cur.line });
        continue;
      }

      // while cond:
      if (first.type === 'KW' && first.value === 'while') {
        if (toks[toks.length - 1].value !== ':') {
          throw new PyError(`Dòng ${cur.line + 1}: Lệnh while cần có dấu hai chấm ":" ở cuối dòng.`, cur.line, 'SyntaxError');
        }
        const ep = createExprParser(toks.slice(1, -1), cur.line);
        const test = ep.parseExpr();
        ep.ensureEnd();
        i++;
        if (i >= lines.length || lines[i].indent <= expectedIndent) {
          throw new PyError(`Dòng ${cur.line + 1}: Sau lệnh while phải có ít nhất một lệnh thụt lề bên trong.`, cur.line, 'IndentationError');
        }
        const bRes = parseBlock(lines, i, lines[i].indent);
        i = bRes.nextIndex;
        body.push({ kind: 'While', test, body: bRes.body, line: cur.line });
        continue;
      }

      // pass / break / continue
      if (first.type === 'KW' && ['pass', 'break', 'continue'].includes(first.value)) {
        if (toks.length > 1) {
          throw new PyError(`Dòng ${cur.line + 1}: Lệnh "${first.value}" đứng riêng một dòng.`, cur.line, 'SyntaxError');
        }
        body.push({ kind: 'Ctrl', op: first.value, line: cur.line });
        i++;
        continue;
      }

      // Assignment (single, augmented, or multi-target: a, b = ...)
      let assignIdx = -1;
      let assignOp = null;
      let depth = 0;
      for (let t = 0; t < toks.length; t++) {
        const tk = toks[t];
        if (tk.type === 'OP' && (tk.value === '(' || tk.value === '[')) depth++;
        else if (tk.type === 'OP' && (tk.value === ')' || tk.value === ']')) depth--;
        else if (depth === 0 && tk.type === 'OP' && ['=', '+=', '-=', '*='].includes(tk.value)) {
          assignIdx = t;
          assignOp = tk.value;
          break;
        }
      }

      if (assignIdx !== -1) {
        const lhs = toks.slice(0, assignIdx);
        const rhs = toks.slice(assignIdx + 1);
        if (lhs.length === 0 || rhs.length === 0) {
          throw new PyError(`Dòng ${cur.line + 1}: Phép gán chưa đủ vế trái hoặc vế phải.`, cur.line, 'SyntaxError');
        }
        const targets = [];
        for (let k = 0; k < lhs.length; k++) {
          if (k % 2 === 0) {
            if (lhs[k].type !== 'ID') {
              throw new PyError(`Dòng ${cur.line + 1}: Tên biến bên trái dấu "${assignOp}" không hợp lệ.`, cur.line, 'SyntaxError');
            }
            targets.push(lhs[k].value);
          } else if (lhs[k].type !== 'OP' || lhs[k].value !== ',') {
            throw new PyError(`Dòng ${cur.line + 1}: Các biến bên trái dấu "=" phải cách nhau bởi dấu phẩy.`, cur.line, 'SyntaxError');
          }
        }
        if (assignOp !== '=' && targets.length > 1) {
          throw new PyError(`Dòng ${cur.line + 1}: Không dùng "${assignOp}" với nhiều biến cùng lúc.`, cur.line, 'SyntaxError');
        }
        const ep = createExprParser(rhs, cur.line);
        const value = ep.parseTupleOrExpr();
        ep.ensureEnd();
        body.push({ kind: 'Assign', targets, op: assignOp, value, line: cur.line });
        i++;
        continue;
      }

      // Expression statement (mainly print(...))
      const ep = createExprParser(toks, cur.line);
      const expr = ep.parseExpr();
      ep.ensureEnd();
      body.push({ kind: 'ExprStmt', expr, line: cur.line });
      i++;
    }
    return { body, nextIndex: i };
  }

  function parse(code) {
    const lines = stripCommentAndCheckForbidden(code);
    if (lines.length === 0) {
      throw new PyError('Chương trình đang trống. Hãy nhập ít nhất một lệnh Python.', 0, 'SyntaxError');
    }
    if (lines[0].indent !== 0) {
      throw new PyError(`Dòng ${lines[0].line + 1}: Dòng đầu tiên không được thụt lề.`, lines[0].line, 'IndentationError');
    }
    const res = parseBlock(lines, 0, 0);
    return res.body;
  }

  function pyFloorDiv(a, b, line) {
    if (b === 0) throw new PyError(`Dòng ${line + 1}: Lỗi chia cho 0.`, line, 'ZeroDivisionError');
    return Math.floor(a / b);
  }

  function pyMod(a, b, line) {
    if (b === 0) throw new PyError(`Dòng ${line + 1}: Lỗi chia lấy dư cho 0.`, line, 'ZeroDivisionError');
    return a - Math.floor(a / b) * b;
  }

  function pyTruthy(v) {
    if (typeof v === 'boolean') return v;
    if (typeof v === 'number') return v !== 0;
    if (typeof v === 'string') return v.length > 0;
    if (Array.isArray(v)) return v.length > 0;
    return Boolean(v);
  }

  function formatPyVal(v) {
    if (typeof v === 'boolean') return v ? 'True' : 'False';
    if (Array.isArray(v)) return '[' + v.map(formatPyVal).join(', ') + ']';
    return String(v);
  }

  function serializeState(env) {
    const snap = {};
    for (const [k, v] of Object.entries(env)) {
      if (typeof v === 'number' || typeof v === 'string' || typeof v === 'boolean') {
        snap[k] = v;
      } else if (Array.isArray(v)) {
        snap[k] = '[' + v.join(', ') + ']';
      }
    }
    return snap;
  }

  function normalizeInputLines(rawInput) {
    if (Array.isArray(rawInput)) {
      return [rawInput.join(' ')];
    }
    return String(rawInput ?? '').replace(/\r\n/g, '\n').split('\n');
  }

  function run(code, rawInput) {
    const startedAt = Date.now();
    let ast;
    try {
      ast = parse(code);
    } catch (err) {
      return {
        ok: false,
        error: err.message || 'Lỗi cú pháp Python.',
        errorLine: typeof err.line === 'number' ? err.line : 0,
        errorType: err.type || 'SyntaxError',
        trace: [],
        stdout: [],
        out: null
      };
    }

    const inputLines = normalizeInputLines(rawInput);
    let inputCursor = 0;
    const env = {};
    const stdout = [];
    const trace = [{ line: -1, state: {}, changed: [], note: 'Nạp dữ liệu thử', out: null, stdout: [] }];
    let steps = 0;

    function checkBudget(line) {
      steps++;
      if (steps > LIMITS.MAX_STEPS) {
        throw new PyError(`Chương trình vượt quá giới hạn ${LIMITS.MAX_STEPS} bước (có thể bị lặp quá nhiều hoặc lặp vô hạn).`, line, 'LimitError');
      }
      if (Date.now() - startedAt > LIMITS.MAX_MS) {
        throw new PyError('Chương trình chạy quá thời gian an toàn cho phép.', line, 'TimeoutError');
      }
    }

    function record(line, note, prevSnap, outVal = null) {
      const snap = serializeState(env);
      const changed = [];
      for (const k of Object.keys(snap)) {
        if (!prevSnap || prevSnap[k] !== snap[k]) changed.push(k);
      }
      trace.push({
        line,
        state: snap,
        changed,
        note,
        out: outVal,
        stdout: stdout.slice()
      });
    }

    function ensureSafeNumber(val, line) {
      if (typeof val !== 'number' || !Number.isFinite(val)) {
        throw new PyError(`Dòng ${line + 1}: Kết quả số học không hợp lệ.`, line, 'OverflowError');
      }
      if (Math.abs(val) > LIMITS.MAX_ABS_INT) {
        throw new PyError(`Dòng ${line + 1}: Giá trị số vượt quá giới hạn an toàn của phòng thí nghiệm.`, line, 'OverflowError');
      }
      return val;
    }

    function evalExpr(node) {
      switch (node.kind) {
        case 'Literal':
          return node.value;
        case 'Name':
          if (node.id === 'int' || node.id === 'str' || node.id === 'abs' || node.id === 'len' || node.id === 'max' || node.id === 'min' || node.id === 'map' || node.id === 'range' || node.id === 'input' || node.id === 'print') {
            return { __builtin: node.id };
          }
          if (!(node.id in env)) {
            throw new PyError(`Dòng ${node.line + 1}: Biến "${node.id}" chưa được tạo trước khi dùng.`, node.line, 'NameError');
          }
          return env[node.id];
        case 'Tuple':
        case 'List':
          return node.items.map(evalExpr);
        case 'UnaryOp': {
          const val = evalExpr(node.arg);
          if (node.op === 'not') return !pyTruthy(val);
          if (typeof val !== 'number') {
            throw new PyError(`Dòng ${node.line + 1}: Không thể dùng dấu "${node.op}" với giá trị này.`, node.line, 'TypeError');
          }
          return node.op === '-' ? -val : +val;
        }
        case 'BoolOp': {
          const l = evalExpr(node.left);
          if (node.op === 'and') return pyTruthy(l) ? evalExpr(node.right) : l;
          return pyTruthy(l) ? l : evalExpr(node.right);
        }
        case 'Compare': {
          let left = evalExpr(node.left);
          for (let i = 0; i < node.ops.length; i++) {
            const op = node.ops[i];
            const right = evalExpr(node.comparators[i]);
            let ok = false;
            if (op === '==') ok = left === right;
            else if (op === '!=') ok = left !== right;
            else if (op === '<') ok = left < right;
            else if (op === '<=') ok = left <= right;
            else if (op === '>') ok = left > right;
            else if (op === '>=') ok = left >= right;
            else if (op === 'in') {
              if (typeof right === 'string' && typeof left === 'string') ok = right.includes(left);
              else if (Array.isArray(right)) ok = right.includes(left);
              else throw new PyError(`Dòng ${node.line + 1}: Không thể kiểm tra "${op}" trên kiểu dữ liệu này.`, node.line, 'TypeError');
            } else if (op === 'not in') {
              if (typeof right === 'string' && typeof left === 'string') ok = !right.includes(left);
              else if (Array.isArray(right)) ok = !right.includes(left);
              else throw new PyError(`Dòng ${node.line + 1}: Không thể kiểm tra "${op}" trên kiểu dữ liệu này.`, node.line, 'TypeError');
            }
            if (!ok) return false;
            left = right;
          }
          return true;
        }
        case 'BinOp': {
          const l = evalExpr(node.left);
          const r = evalExpr(node.right);
          if (node.op === '+') {
            if (typeof l === 'string' && typeof r === 'string') {
              const out = l + r;
              if (out.length > LIMITS.MAX_STR_LEN) throw new PyError(`Dòng ${node.line + 1}: Xâu quá dài.`, node.line, 'LimitError');
              return out;
            }
            if (typeof l === 'number' && typeof r === 'number') return ensureSafeNumber(l + r, node.line);
            throw new PyError(`Dòng ${node.line + 1}: Không thể cộng hai kiểu dữ liệu khác nhau.`, node.line, 'TypeError');
          }
          if (node.op === '*') {
            if (typeof l === 'string' && typeof r === 'number') {
              const cnt = Math.max(0, Math.trunc(r));
              if (l.length * cnt > LIMITS.MAX_STR_LEN) throw new PyError(`Dòng ${node.line + 1}: Xâu quá dài.`, node.line, 'LimitError');
              return l.repeat(cnt);
            }
            if (typeof l === 'number' && typeof r === 'string') {
              const cnt = Math.max(0, Math.trunc(l));
              if (r.length * cnt > LIMITS.MAX_STR_LEN) throw new PyError(`Dòng ${node.line + 1}: Xâu quá dài.`, node.line, 'LimitError');
              return r.repeat(cnt);
            }
            if (typeof l === 'number' && typeof r === 'number') return ensureSafeNumber(l * r, node.line);
            throw new PyError(`Dòng ${node.line + 1}: Không thể nhân hai kiểu dữ liệu này.`, node.line, 'TypeError');
          }
          if (typeof l !== 'number' || typeof r !== 'number') {
            throw new PyError(`Dòng ${node.line + 1}: Phép toán "${node.op}" chỉ dùng với số.`, node.line, 'TypeError');
          }
          if (node.op === '-') return ensureSafeNumber(l - r, node.line);
          if (node.op === '/') {
            if (r === 0) throw new PyError(`Dòng ${node.line + 1}: Lỗi chia cho 0.`, node.line, 'ZeroDivisionError');
            return ensureSafeNumber(l / r, node.line);
          }
          if (node.op === '//') return ensureSafeNumber(pyFloorDiv(l, r, node.line), node.line);
          if (node.op === '%') return ensureSafeNumber(pyMod(l, r, node.line), node.line);
          if (node.op === '**') {
            if (Math.abs(r) > LIMITS.MAX_EXP) {
              throw new PyError(`Dòng ${node.line + 1}: Số mũ vượt quá giới hạn an toàn (${LIMITS.MAX_EXP}).`, node.line, 'LimitError');
            }
            return ensureSafeNumber(Math.pow(l, r), node.line);
          }
          throw new PyError(`Dòng ${node.line + 1}: Toán tử "${node.op}" chưa hỗ trợ.`, node.line, 'SyntaxError');
        }
        case 'Attr': {
          const obj = evalExpr(node.object);
          return { __method: node.attr, receiver: obj };
        }
        case 'Index': {
          const obj = evalExpr(node.object);
          const idx = evalExpr(node.index);
          if (typeof idx !== 'number' || !Number.isInteger(idx)) {
            throw new PyError(`Dòng ${node.line + 1}: Chỉ số truy cập phải là số nguyên.`, node.line, 'TypeError');
          }
          if (typeof obj !== 'string' && !Array.isArray(obj)) {
            throw new PyError(`Dòng ${node.line + 1}: Không thể lấy chỉ số từ giá trị này.`, node.line, 'TypeError');
          }
          const realIdx = idx < 0 ? obj.length + idx : idx;
          if (realIdx < 0 || realIdx >= obj.length) {
            throw new PyError(`Dòng ${node.line + 1}: Chỉ số ${idx} vượt ngoài phạm vi.`, node.line, 'IndexError');
          }
          return obj[realIdx];
        }
        case 'Call': {
          const callee = evalExpr(node.callee);
          const args = node.args.map(evalExpr);
          if (callee && callee.__method) {
            const { __method: m, receiver } = callee;
            if (typeof receiver === 'string') {
              if (m === 'split') {
                if (args.length === 0) {
                  const trimmed = receiver.trim();
                  return trimmed ? trimmed.split(/\s+/) : [];
                }
                return receiver.split(String(args[0]));
              }
              if (m === 'strip') return receiver.trim();
              if (m === 'lower') return receiver.toLowerCase();
              if (m === 'upper') return receiver.toUpperCase();
              if (m === 'count') {
                const sub = String(args[0] ?? '');
                if (!sub) return receiver.length + 1;
                let cnt = 0;
                let pos = 0;
                while ((pos = receiver.indexOf(sub, pos)) !== -1) {
                  cnt++;
                  pos += sub.length;
                }
                return cnt;
              }
            }
            throw new PyError(`Dòng ${node.line + 1}: Phương thức ".${m}()" không thuộc tập cú pháp tiểu học.`, node.line, 'AttributeError');
          }
          if (!callee || !callee.__builtin) {
            throw new PyError(`Dòng ${node.line + 1}: Không thể gọi hàm này.`, node.line, 'TypeError');
          }
          switch (callee.__builtin) {
            case 'input': {
              if (inputCursor >= inputLines.length) {
                return '';
              }
              return inputLines[inputCursor++];
            }
            case 'int': {
              if (args.length !== 1) throw new PyError(`Dòng ${node.line + 1}: Hàm int() nhận đúng 1 giá trị.`, node.line, 'TypeError');
              const v = args[0];
              if (typeof v === 'number') return Math.trunc(v);
              if (typeof v === 'boolean') return v ? 1 : 0;
              if (typeof v === 'string' && /^-?\d+$/.test(v.trim())) {
                return parseInt(v.trim(), 10);
              }
              throw new PyError(`Dòng ${node.line + 1}: Không thể đổi "${v}" thành số nguyên.`, node.line, 'ValueError');
            }
            case 'str':
              return args.length ? formatPyVal(args[0]) : '';
            case 'len': {
              const v = args[0];
              if (typeof v === 'string' || Array.isArray(v)) return v.length;
              throw new PyError(`Dòng ${node.line + 1}: Hàm len() dùng cho xâu hoặc danh sách.`, node.line, 'TypeError');
            }
            case 'abs':
              if (typeof args[0] !== 'number') throw new PyError(`Dòng ${node.line + 1}: Hàm abs() cần một số.`, node.line, 'TypeError');
              return Math.abs(args[0]);
            case 'max':
              if (args.length === 1 && Array.isArray(args[0])) return Math.max(...args[0]);
              return Math.max(...args);
            case 'min':
              if (args.length === 1 && Array.isArray(args[0])) return Math.min(...args[0]);
              return Math.min(...args);
            case 'map': {
              if (args.length !== 2 || !args[0] || !args[0].__builtin || !Array.isArray(args[1])) {
                throw new PyError(`Dòng ${node.line + 1}: Dùng map(int, input().split()) để đọc nhiều số nguyên.`, node.line, 'TypeError');
              }
              if (args[0].__builtin === 'int') {
                return args[1].map((item) => {
                  const s = String(item).trim();
                  if (!/^-?\d+$/.test(s)) {
                    throw new PyError(`Dòng ${node.line + 1}: "${item}" không phải số nguyên.`, node.line, 'ValueError');
                  }
                  return parseInt(s, 10);
                });
              }
              if (args[0].__builtin === 'str') return args[1].map(formatPyVal);
              throw new PyError(`Dòng ${node.line + 1}: map() chỉ hỗ trợ int hoặc str.`, node.line, 'TypeError');
            }
            case 'range': {
              let start = 0, stop = 0, step = 1;
              if (args.length === 1) stop = args[0];
              else if (args.length === 2) [start, stop] = args;
              else if (args.length === 3) [start, stop, step] = args;
              else throw new PyError(`Dòng ${node.line + 1}: range() nhận từ 1 đến 3 số nguyên.`, node.line, 'TypeError');
              if (![start, stop, step].every((x) => typeof x === 'number' && Number.isInteger(x))) {
                throw new PyError(`Dòng ${node.line + 1}: Tham số của range() phải là số nguyên.`, node.line, 'TypeError');
              }
              if (step === 0) throw new PyError(`Dòng ${node.line + 1}: Bước nhảy của range() không được bằng 0.`, node.line, 'ValueError');
              const seq = [];
              if (step > 0) {
                for (let x = start; x < stop; x += step) {
                  seq.push(x);
                  if (seq.length > LIMITS.MAX_LOOP_ITERS) {
                    throw new PyError(`Dòng ${node.line + 1}: range() vượt quá ${LIMITS.MAX_LOOP_ITERS} lượt an toàn.`, node.line, 'LimitError');
                  }
                }
              } else {
                for (let x = start; x > stop; x += step) {
                  seq.push(x);
                  if (seq.length > LIMITS.MAX_LOOP_ITERS) {
                    throw new PyError(`Dòng ${node.line + 1}: range() vượt quá ${LIMITS.MAX_LOOP_ITERS} lượt an toàn.`, node.line, 'LimitError');
                  }
                }
              }
              return seq;
            }
            case 'print': {
              const printed = args.map(formatPyVal).join(' ');
              stdout.push(printed);
              return { __printed: printed };
            }
            default:
              throw new PyError(`Dòng ${node.line + 1}: Hàm "${callee.__builtin}()" chưa hỗ trợ.`, node.line, 'NameError');
          }
        }
        default:
          throw new PyError(`Dòng ${node.line + 1}: Biểu thức chưa được hỗ trợ.`, node.line, 'SyntaxError');
      }
    }

    function execBlock(stmts) {
      for (const stmt of stmts) {
        const signal = execStmt(stmt);
        if (signal) return signal;
      }
      return null;
    }

    function execStmt(stmt) {
      checkBudget(stmt.line);
      const prevSnap = serializeState(env);

      switch (stmt.kind) {
        case 'Ctrl':
          if (stmt.op === 'pass') {
            record(stmt.line, 'Bỏ qua (pass)', prevSnap);
            return null;
          }
          record(stmt.line, stmt.op === 'break' ? 'Thoát vòng lặp' : 'Sang lượt lặp tiếp', prevSnap);
          return stmt.op;

        case 'Assign': {
          const val = evalExpr(stmt.value);
          if (stmt.targets.length > 1) {
            if (!Array.isArray(val) || val.length !== stmt.targets.length) {
              throw new PyError(`Dòng ${stmt.line + 1}: Cần đúng ${stmt.targets.length} giá trị để gán cho ${stmt.targets.join(', ')}.`, stmt.line, 'ValueError');
            }
            stmt.targets.forEach((name, idx) => {
              env[name] = val[idx];
            });
            const summary = stmt.targets.map((name) => `${name} = ${formatPyVal(env[name])}`).join(', ');
            record(stmt.line, `Gán ${summary}`, prevSnap);
          } else {
            const name = stmt.targets[0];
            if (stmt.op === '=') {
              env[name] = val;
            } else {
              if (!(name in env)) {
                throw new PyError(`Dòng ${stmt.line + 1}: Biến "${name}" chưa được khởi tạo.`, stmt.line, 'NameError');
              }
              const cur = env[name];
              if (stmt.op === '+=') env[name] = typeof cur === 'string' ? cur + val : ensureSafeNumber(cur + val, stmt.line);
              else if (stmt.op === '-=') env[name] = ensureSafeNumber(cur - val, stmt.line);
              else if (stmt.op === '*=') env[name] = ensureSafeNumber(cur * val, stmt.line);
            }
            record(stmt.line, `Cập nhật ${name} = ${formatPyVal(env[name])}`, prevSnap);
          }
          return null;
        }

        case 'ExprStmt': {
          const res = evalExpr(stmt.expr);
          if (res && typeof res === 'object' && '__printed' in res) {
            const parsedOut = /^-?\d+$/.test(res.__printed.trim()) ? parseInt(res.__printed.trim(), 10) : res.__printed;
            record(stmt.line, `In ra kết quả: ${res.__printed}`, prevSnap, parsedOut);
          } else {
            record(stmt.line, 'Thực hiện biểu thức', prevSnap);
          }
          return null;
        }

        case 'If': {
          let matched = false;
          for (const br of stmt.branches) {
            const cond = pyTruthy(evalExpr(br.test));
            record(br.line, `Kiểm tra điều kiện → ${cond ? 'Đúng' : 'Sai'}`, prevSnap);
            if (cond) {
              matched = true;
              const sig = execBlock(br.body);
              if (sig) return sig;
              break;
            }
          }
          if (!matched && stmt.elseBody.length > 0) {
            const sig = execBlock(stmt.elseBody);
            if (sig) return sig;
          }
          return null;
        }

        case 'For': {
          const iterable = evalExpr(stmt.iter);
          let items;
          if (typeof iterable === 'string') {
            items = [...iterable];
          } else if (Array.isArray(iterable)) {
            items = iterable;
          } else {
            throw new PyError(`Dòng ${stmt.line + 1}: Không thể lặp trên giá trị này.`, stmt.line, 'TypeError');
          }
          if (items.length === 0) {
            record(stmt.line, 'Vòng lặp 0 lượt (không chạy thân lặp)', prevSnap);
            return null;
          }
          for (let idx = 0; idx < items.length; idx++) {
            if (idx >= LIMITS.MAX_LOOP_ITERS) {
              throw new PyError(`Dòng ${stmt.line + 1}: Vòng lặp vượt quá ${LIMITS.MAX_LOOP_ITERS} lượt an toàn.`, stmt.line, 'LimitError');
            }
            const before = serializeState(env);
            env[stmt.target] = items[idx];
            record(stmt.line, `Lặp ${stmt.target} = ${formatPyVal(items[idx])}`, before);
            const sig = execBlock(stmt.body);
            if (sig === 'break') break;
          }
          return null;
        }

        case 'While': {
          let iters = 0;
          while (true) {
            checkBudget(stmt.line);
            const cond = pyTruthy(evalExpr(stmt.test));
            record(stmt.line, `Kiểm tra while → ${cond ? 'Tiếp tục' : 'Dừng'}`, serializeState(env));
            if (!cond) break;
            iters++;
            if (iters > LIMITS.MAX_LOOP_ITERS) {
              throw new PyError(`Dòng ${stmt.line + 1}: Vòng lặp while vượt quá ${LIMITS.MAX_LOOP_ITERS} lượt an toàn.`, stmt.line, 'LimitError');
            }
            const sig = execBlock(stmt.body);
            if (sig === 'break') break;
          }
          return null;
        }

        default:
          return null;
      }
    }

    try {
      execBlock(ast);
    } catch (err) {
      return {
        ok: false,
        error: err.message || 'Lỗi khi chạy chương trình Python.',
        errorLine: typeof err.line === 'number' ? err.line : 0,
        errorType: err.type || 'RuntimeError',
        trace,
        stdout,
        out: null
      };
    }

    const lastOutText = stdout.length > 0 ? stdout[stdout.length - 1] : null;
    let outVal = null;
    if (lastOutText !== null) {
      outVal = /^-?\d+$/.test(lastOutText.trim()) ? parseInt(lastOutText.trim(), 10) : lastOutText;
    }

    return {
      ok: true,
      error: null,
      errorLine: -1,
      errorType: null,
      trace,
      stdout,
      out: outVal
    };
  }

  const api = { LIMITS, parse, run };
  global.ThtLab = global.ThtLab || {};
  global.ThtLab.PythonVM = api;
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
})(typeof window !== 'undefined' ? window : globalThis);
