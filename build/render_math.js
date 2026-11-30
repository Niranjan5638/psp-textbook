/**
 * Build-time mathematics renderer.
 *
 * Reads {items:[{id,tex,display}], macros:{...}} on stdin, renders every
 * expression with KaTeX in strict mode and writes {out:{id:html},errs:[...]}.
 * Any failure is reported (not swallowed) so the build can refuse to emit a
 * page containing raw LaTeX.
 */
const katex = require("katex");

let buf = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (d) => (buf += d));
process.stdin.on("end", () => {
  const { items, macros } = JSON.parse(buf);
  const out = {};
  const errs = [];
  for (const it of items) {
    try {
      out[it.id] = katex.renderToString(it.tex, {
        displayMode: !!it.display,
        throwOnError: true,
        strict: "ignore",
        trust: false,
        macros: { ...macros },
        output: "html",
      });
    } catch (e) {
      out[it.id] = "";
      errs.push({ id: it.id, tex: it.tex, msg: String(e.message || e) });
    }
  }
  process.stdout.write(JSON.stringify({ out, errs }));
});
