/* What Enter should do in the practice editor. CodeMirror's own Python mode guesses the indent badly (it never dedents after return/pass, loses the
   place inside brackets, and trips over comments), so the editor asks this instead.
   pyNewline(line, ch) -> {text, back}: `text` is inserted at the cursor (a newline plus the right indent) and the cursor then moves `back` characters left. */
const INDENT = 4;
const CLOSER = {'(': ')', '[': ']', '{': '}'};

function scanLine(s) {                    // the code part of s: strings and the comment dropped; plus the brackets that are still open at the end
  const open = [];
  let code = '', q = null;
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (q) {
      if (c === '\\') i++;
      else if (s.startsWith(q, i)) { i += q.length - 1; q = null; }
      continue;
    }
    if (c === '#') break;
    if (c === '"' || c === "'") { q = s.startsWith(c.repeat(3), i) ? c.repeat(3) : c; i += q.length - 1; continue; }
    if (CLOSER[c]) open.push({c, i});
    else if (c === ')' || c === ']' || c === '}') open.pop();
    code += c;
  }
  return {code, open};
}

function pyNewline(line, ch, inString) {
  const before = line.slice(0, ch), after = line.slice(ch);
  const base = before.match(/^ */)[0].length;
  const gap = after.match(/^[ \t]*/)[0].length;       // spaces right after the cursor are dropped, so the moved text lands exactly on the indent
  const nl = n => '\n' + ' '.repeat(Math.max(0, n));
  if (inString) return {text: nl(base), back: 0, drop: gap};          // inside a docstring or other string: just keep the indent
  const {code, open} = scanLine(before);
  const top = open[open.length - 1];
  if (top) {
    if (before.trimEnd().endsWith(top.c) && after.trimStart()[0] === CLOSER[top.c]) {    // pressed Enter between () [] {}: the closer goes to its own line
      const mid = nl(base + INDENT);
      return {text: mid + nl(base), back: nl(base).length, drop: gap};
    }
    const rest = before.slice(top.i + 1);
    return {text: nl(rest.trim() ? top.i + 1 : base + INDENT), back: 0, drop: gap};    // line up under the first item, or hang by one indent
  }
  const c = code.trimEnd();
  if (c.endsWith(':') || c.endsWith('\\')) return {text: nl(base + INDENT), back: 0, drop: gap};
  if (/^\s*(return|pass|break|continue|raise)\b/.test(c)) return {text: nl(base - INDENT), back: 0, drop: gap};
  return {text: nl(base), back: 0, drop: gap};
}

if (typeof module !== 'undefined') module.exports = {pyNewline};
