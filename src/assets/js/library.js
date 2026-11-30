/* Filtering for the theorem library and the glossary. */
(function () {
  "use strict";

  function wire(opts) {
    const input = document.getElementById(opts.input);
    const modSel = document.getElementById(opts.module);
    const count = document.getElementById(opts.count);
    const extra = opts.extra ? document.getElementById(opts.extra) : null;
    const items = Array.from(document.querySelectorAll(opts.item));
    if (!items.length) return;

    const textOf = (el) => el.textContent.toLowerCase();

    function apply() {
      const q = (input?.value || "").trim().toLowerCase();
      const m = modSel?.value || "";
      let shown = 0;
      items.forEach((el) => {
        let ok = true;
        if (q && !textOf(el).includes(q)) ok = false;
        if (m && el.dataset.module !== m) ok = false;
        if (extra && extra.checked && el.dataset.sup === "1") ok = false;
        el.hidden = !ok;
        if (ok) shown++;
      });
      if (count) count.textContent = shown + " of " + items.length + " shown";
    }

    input?.addEventListener("input", apply);
    modSel?.addEventListener("change", apply);
    extra?.addEventListener("change", apply);
    apply();

    // deep link: theorems.html?module=3
    const p = new URLSearchParams(location.search);
    if (p.get("module") && modSel) {
      modSel.value = p.get("module");
      apply();
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    if (document.getElementById("thmSearch")) {
      wire({ input: "thmSearch", module: "thmModule", count: "thmCount", item: ".thm-card", extra: "thmCoreOnly" });
    }
    if (document.getElementById("glossSearch")) {
      wire({ input: "glossSearch", module: "glossModule", count: "glossCount", item: ".gloss-card" });
    }
    // alphabetical jump links
    document.querySelectorAll(".alpha-index .letter").forEach((a) => {
      a.addEventListener("click", (e) => {
        const letter = a.textContent.trim();
        const target = Array.from(document.querySelectorAll(".gloss-card")).find(
          (c) => !c.hidden && (c.dataset.term || "").toLowerCase().startsWith(letter.toLowerCase())
        );
        if (target) {
          e.preventDefault();
          target.scrollIntoView({ behavior: "smooth", block: "start" });
          target.style.outline = "2px solid var(--accent)";
          setTimeout(() => (target.style.outline = ""), 1600);
        }
      });
    });
  });
})();
