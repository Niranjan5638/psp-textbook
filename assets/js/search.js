/* Full search page: query the prebuilt index, filter by kind and module. */
(function () {
  "use strict";
  document.addEventListener("DOMContentLoaded", async () => {
    const input = document.getElementById("pageSearch");
    const out = document.getElementById("searchResults");
    const meta = document.getElementById("searchMeta");
    if (!input || !out) return;

    let idx = [];
    try {
      const r = await fetch("assets/data/search-index.json");
      idx = r.ok ? await r.json() : [];
    } catch (e) {
      meta.textContent = "The search index could not be loaded. Browse the module pages instead.";
      return;
    }
    meta.textContent = idx.length + " indexed sections. Matching is on whole words and phrases.";

    const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
    const hl = (text, q) => {
      if (!q) return esc(text);
      const i = text.toLowerCase().indexOf(q.toLowerCase());
      if (i < 0) return esc(text);
      return esc(text.slice(0, i)) + "<mark>" + esc(text.slice(i, i + q.length)) + "</mark>" + esc(text.slice(i + q.length));
    };

    function search(q) {
      const query = q.trim().toLowerCase();
      out.innerHTML = "";
      if (!query) { meta.textContent = idx.length + " indexed sections. Type a term to begin."; return; }
      const words = query.split(/\s+/);
      const hits = idx.map((e) => {
        const hay = (e.t + " " + e.s).toLowerCase();
        let score = 0;
        words.forEach((w) => {
          if (e.t.toLowerCase().includes(w)) score += 6;
          if (hay.includes(w)) score += 2;
        });
        return { e, score };
      }).filter((h) => h.score > 0).sort((a, b) => b.score - a.score).slice(0, 60);

      meta.textContent = hits.length ? hits.length + " result" + (hits.length === 1 ? "" : "s") + " for \u201c" + q + "\u201d"
                                     : "No result for \u201c" + q + "\u201d. Try a shorter term or a synonym.";
      hits.forEach(({ e }) => {
        const a = document.createElement("a");
        a.className = "sr-item";
        a.href = e.u;
        a.innerHTML = "<h3><span class='sr-kind'>" + esc(e.k) + " \u00b7 module " + e.m + "</span>" +
          hl(e.t, query) + "</h3><p>" + hl(e.s.slice(0, 220), query) + "\u2026</p>";
        out.appendChild(a);
      });
    }

    let t;
    input.addEventListener("input", () => { clearTimeout(t); t = setTimeout(() => search(input.value), 120); });
    const p = new URLSearchParams(location.search);
    if (p.get("q")) { input.value = p.get("q"); search(p.get("q")); }
  });
})();
