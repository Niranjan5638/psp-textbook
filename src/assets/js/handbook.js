/* Master formula handbook: cross-module search over the formula database. */
(function () {
  "use strict";
  document.addEventListener("DOMContentLoaded", () => {
    const holder = document.getElementById("handbookData");
    const list = document.getElementById("handbookList");
    if (!holder || !list) return;

    let data;
    try { data = JSON.parse(holder.textContent); } catch (e) { return; }

    const input = document.getElementById("hbSearch");
    const modSel = document.getElementById("hbModule");
    const count = document.getElementById("hbCount");

    function render() {
      const q = (input.value || "").trim().toLowerCase();
      const m = modSel.value;
      const words = q.split(/\s+/).filter(Boolean);
      const rows = data.filter((f) => {
        if (m && String(f.module) !== m) return false;
        if (!words.length) return true;
        const hay = (f.name + " " + f.symbols + " " + f.conditions + " " + f.interp + " " + f.cat).toLowerCase();
        return words.every((w) => hay.includes(w));
      });
      list.innerHTML = rows.map((f) => (
        '<article class="hb-item" id="f-' + f.id + '">' +
        "<h3>Module " + f.module + " &middot; " + escapeHtml(f.cat) + " &mdash; " + escapeHtml(f.name) + "</h3>" +
        '<div class="hb-tex">' + f.tex + "</div>" +
        "<p><strong>Symbols.</strong> " + f.symbols + "</p>" +
        "<p><strong>Conditions.</strong> " + f.conditions + "</p>" +
        "<p>" + f.interp + "</p>" +
        '<p class="hb-meta">Explained in <a href="' + f.ref + '">' + escapeHtml(f.refTitle) + "</a></p>" +
        "</article>"
      )).join("") || '<p class="muted">No formula matches those terms. Try fewer words.</p>';
      count.textContent = rows.length + " of " + data.length + " formulas";
    }

    function escapeHtml(s) {
      return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
    }

    let t;
    input.addEventListener("input", () => { clearTimeout(t); t = setTimeout(render, 110); });
    modSel.addEventListener("change", render);
    render();

    const p = new URLSearchParams(location.search);
    if (p.get("q")) { input.value = p.get("q"); render(); }
  });
})();
