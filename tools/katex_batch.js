#!/usr/bin/env node
/* Batch KaTeX renderer: reads {"exprs": [{"tex": "...", "display": true|false}]}
   on stdin and writes {"html": [...], "errors": [...]} on stdout.
   Server-side so the PDF build is deterministic -- nothing depends on the page
   finishing its own JavaScript before the print starts. */
const katex = require('/home/dsh/genspace/qubitick_formal/katex/node_modules/katex');

let raw = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', c => raw += c);
process.stdin.on('end', () => {
  const input = JSON.parse(raw);
  const html = [], errors = [];
  input.exprs.forEach((e, i) => {
    try {
      html.push(katex.renderToString(e.tex, {
        displayMode: !!e.display, throwOnError: true, strict: false, trust: false,
      }));
    } catch (err) {
      html.push(`<span class="katex-error">${String(err.message).slice(0, 200)}</span>`);
      errors.push({ i, tex: e.tex.slice(0, 120), message: String(err.message).slice(0, 200) });
    }
  });
  process.stdout.write(JSON.stringify({ html, errors }));
});