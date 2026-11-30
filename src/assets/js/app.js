/* Site behaviour: theme, navigation, progress tracking, quick search.
   Everything is progressive enhancement — every page reads without JavaScript. */
(function () {
  "use strict";

  const LS = {
    theme: "psp.theme",
    progress: "psp.progress",
    quiz: "psp.quiz",
  };

  const store = {
    get(key, fallback) {
      try {
        const raw = localStorage.getItem(key);
        return raw ? JSON.parse(raw) : fallback;
      } catch (e) {
        return fallback;
      }
    },
    set(key, value) {
      try {
        localStorage.setItem(key, JSON.stringify(value));
      } catch (e) {
        /* storage may be disabled; progress simply does not persist */
      }
    },
  };

  /* ------------------------------------------------------------- theme */
  function initTheme() {
    const btn = document.getElementById("themeBtn");
    const root = document.documentElement;
    if (!btn) return;
    const apply = (mode) => {
      root.dataset.theme = mode;
      btn.setAttribute("aria-label", mode === "dark" ? "Switch to light theme" : "Switch to dark theme");
      btn.title = mode === "dark" ? "Light theme" : "Dark theme";
    };
    apply(root.dataset.theme || "light");
    btn.addEventListener("click", () => {
      const next = root.dataset.theme === "dark" ? "light" : "dark";
      apply(next);
      try { localStorage.setItem(LS.theme, next); } catch (e) {}
    });
  }

  /* ----------------------------------------------------------- sidebar */
  function initSidebar() {
    const btn = document.getElementById("menuBtn");
    const side = document.getElementById("sidebar");
    if (!btn || !side) return;
    const scrim = document.createElement("div");
    scrim.className = "scrim";
    document.body.appendChild(scrim);

    const close = () => {
      side.classList.remove("open");
      scrim.classList.remove("show");
      btn.setAttribute("aria-expanded", "false");
    };
    const open = () => {
      side.classList.add("open");
      scrim.classList.add("show");
      btn.setAttribute("aria-expanded", "true");
    };
    btn.addEventListener("click", () => {
      side.classList.contains("open") ? close() : open();
    });
    scrim.addEventListener("click", close);
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && side.classList.contains("open")) { close(); btn.focus(); }
    });
    side.addEventListener("click", (e) => {
      if (e.target.tagName === "A" && window.innerWidth <= 1024) close();
    });
  }

  /* ---------------------------------------------------------- back top */
  function initToTop() {
    const btn = document.getElementById("toTop");
    if (!btn) return;
    const onScroll = () => { btn.hidden = window.scrollY < 600; };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    btn.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
      document.getElementById("main")?.focus({ preventScroll: true });
    });
  }

  /* ---------------------------------------------------------- progress */
  const Progress = {
    data() {
      const d = store.get(LS.progress, { topics: {}, recent: [] });
      d.topics = d.topics || {};
      d.recent = d.recent || [];
      return d;
    },
    save(d) { store.set(LS.progress, d); },
    mark(file, title, module, on) {
      const d = this.data();
      if (on) {
        d.topics[file] = { at: Date.now(), title, module };
        d.recent = [{ file, title, module, at: Date.now() }]
          .concat(d.recent.filter((r) => r.file !== file)).slice(0, 6);
      } else {
        delete d.topics[file];
        d.recent = d.recent.filter((r) => r.file !== file);
      }
      this.save(d);
      document.dispatchEvent(new CustomEvent("psp:progress", { detail: d }));
    },
    done(file) { return !!this.data().topics[file]; },
  };
  window.PSPProgress = Progress;

  function initMark() {
    const btn = document.querySelector(".mark-btn");
    if (!btn) return;
    const file = btn.dataset.mark;
    const article = document.querySelector("article.topic");
    const title = document.querySelector(".topic-head h1")?.textContent?.trim() || file;
    const module = document.querySelector(".eyebrow")?.textContent?.match(/Module (\d)/)?.[1] || "1";
    const sync = () => {
      const on = Progress.done(file);
      btn.setAttribute("aria-pressed", String(on));
      btn.textContent = on ? "Studied \u2713" : "Mark as studied";
    };
    sync();
    btn.addEventListener("click", () => {
      Progress.mark(file, title, module, !Progress.done(file));
      sync();
      if (article) article.dataset.studied = String(Progress.done(file));
    });
  }

  function initHomeProgress() {
    const grid = document.getElementById("progressGrid");
    if (!grid) return;
    let course = null;

    const render = () => {
      if (!course) return;
      const data = Progress.data();
      grid.innerHTML = "";
      let totalDone = 0, totalAll = 0;
      course.modules.forEach((m) => {
        const done = m.topics.filter((t) => data.topics[t.file]).length;
        const pct = m.topics.length ? Math.round((done / m.topics.length) * 100) : 0;
        totalDone += done; totalAll += m.topics.length;
        const cell = document.createElement("div");
        cell.className = "prog-cell";
        cell.innerHTML =
          '<span class="prog-label">Module ' + m.n + " &middot; " + m.short + "</span>" +
          '<div class="prog-bar" role="progressbar" aria-valuenow="' + pct +
          '" aria-valuemin="0" aria-valuemax="100" aria-label="Module ' + m.n + ' progress"><span style="width:' + pct + '%"></span></div>' +
          '<span class="prog-num">' + done + " / " + m.topics.length + " topics</span>";
        grid.appendChild(cell);
      });
      const overall = document.createElement("div");
      overall.className = "prog-cell";
      const pct = totalAll ? Math.round((totalDone / totalAll) * 100) : 0;
      overall.innerHTML =
        '<span class="prog-label">Whole syllabus</span>' +
        '<div class="prog-bar"><span style="width:' + pct + '%"></span></div>' +
        '<span class="prog-num">' + totalDone + " / " + totalAll + " topics &middot; " + pct + "%</span>";
      grid.appendChild(overall);

      const recent = document.getElementById("recentTopics");
      if (recent) {
        recent.textContent = data.recent.length
          ? "Recently studied: " + data.recent.map((r) => r.title).slice(0, 3).join(" \u00b7 ")
          : "Nothing marked as studied yet.";
      }
      document.querySelectorAll(".prog-inline").forEach((el) => {
        const n = Number(el.dataset.module);
        const m = course.modules.find((x) => x.n === n);
        if (!m) return;
        const done = m.topics.filter((t) => data.topics[t.file]).length;
        el.textContent = done + "/" + m.topics.length + " studied";
      });
    };
    render();
    document.addEventListener("psp:progress", render);

    const inline = document.getElementById("courseData");
    if (inline) {
      try { course = JSON.parse(inline.textContent); render(); } catch (e) {}
    }
    fetch("assets/data/course.json")
      .then((r) => (r.ok ? r.json() : null))
      .then((c) => {
        if (!course) { course = c; render(); }
      })
      .catch(() => {
        if (!course) {
          grid.innerHTML = '<p class="muted small">The course map could not be loaded, so per-module bars are unavailable. Topic progress is still recorded when you mark topics as studied.</p>';
        }
      });

    const reset = document.getElementById("resetProgress");
    if (reset) {
      reset.addEventListener("click", () => {
        if (!confirm("Reset all locally stored progress (topics studied and quiz scores)? This cannot be undone.")) return;
        try {
          localStorage.removeItem(LS.progress);
          localStorage.removeItem(LS.quiz);
        } catch (e) {}
        render();
      });
    }
  }

  /* ------------------------------------------------------------- search */
  function initQuickSearch() {
    let indexPromise = null;
    const load = () => {
      if (!indexPromise) {
        indexPromise = fetch("assets/data/search-index.json")
          .then((r) => (r.ok ? r.json() : []))
          .catch(() => []);
      }
      return indexPromise;
    };

    const overlay = document.createElement("div");
    overlay.className = "search-overlay";
    overlay.setAttribute("role", "dialog");
    overlay.setAttribute("aria-modal", "true");
    overlay.setAttribute("aria-label", "Search the textbook");
    overlay.innerHTML =
      '<div class="search-modal"><input type="search" id="qsInput" placeholder="Search topics, theorems, formulas, glossary\u2026" aria-label="Search query" autocomplete="off"><div class="search-results" id="qsResults"></div></div>';
    document.body.appendChild(overlay);

    const input = overlay.querySelector("#qsInput");
    const results = overlay.querySelector("#qsResults");

    const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
    const highlight = (text, q) => {
      if (!q) return esc(text);
      const i = text.toLowerCase().indexOf(q.toLowerCase());
      if (i < 0) return esc(text);
      return esc(text.slice(0, i)) + "<mark>" + esc(text.slice(i, i + q.length)) + "</mark>" + esc(text.slice(i + q.length));
    };

    const run = async (q) => {
      const idx = await load();
      const query = q.trim().toLowerCase();
      results.innerHTML = "";
      if (!query) {
        results.innerHTML = '<p class="muted small" style="padding:.5rem .8rem">Type to search across ' +
          idx.length + " indexed sections.</p>";
        return;
      }
      const words = query.split(/\s+/);
      const hits = idx
        .map((e) => {
          const hay = (e.t + " " + e.s).toLowerCase();
          let score = 0;
          words.forEach((w) => {
            if (e.t.toLowerCase().includes(w)) score += 6;
            if (hay.includes(w)) score += 2;
          });
          return { e, score };
        })
        .filter((h) => h.score > 0)
        .sort((a, b) => b.score - a.score)
        .slice(0, 12);
      if (!hits.length) {
        results.innerHTML = '<p class="muted small" style="padding:.5rem .8rem">No match. Try a shorter or different term.</p>';
        return;
      }
      hits.forEach(({ e }) => {
        const a = document.createElement("a");
        a.className = "sr-item";
        a.href = e.u;
        a.innerHTML = "<h3><span class='sr-kind'>" + esc(e.k) + "</span>" + highlight(e.t, query) + "</h3><p>" +
          highlight(e.s.slice(0, 180), query) + "\u2026</p>";
        results.appendChild(a);
      });
    };

    let t;
    input.addEventListener("input", () => {
      clearTimeout(t);
      t = setTimeout(() => run(input.value), 120);
    });
    const close = () => { overlay.classList.remove("open"); };
    const open = () => {
      overlay.classList.add("open");
      input.focus();
      input.select();
      run(input.value);
    };
    overlay.addEventListener("click", (e) => { if (e.target === overlay) close(); });
    document.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        overlay.classList.contains("open") ? close() : open();
      } else if (e.key === "Escape" && overlay.classList.contains("open")) {
        close();
      }
    });
    document.querySelectorAll(".search-btn").forEach((b) => {
      b.addEventListener("click", (e) => {
        if (e.metaKey || e.ctrlKey) return;
        e.preventDefault();
        open();
      });
    });
  }

  /* --------------------------------------------------------- local toc */
  function initScrollSpy() {
    const links = Array.from(document.querySelectorAll(".local-toc a"));
    if (!links.length || !("IntersectionObserver" in window)) return;
    const map = new Map();
    links.forEach((a) => {
      const id = a.getAttribute("href").slice(1);
      const el = document.getElementById(id);
      if (el) map.set(el, a);
    });
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          links.forEach((l) => l.classList.remove("active"));
          const a = map.get(en.target);
          if (a) a.classList.add("active");
        }
      });
    }, { rootMargin: "-15% 0px -70% 0px" });
    map.forEach((_, el) => obs.observe(el));
  }

  document.addEventListener("DOMContentLoaded", () => {
    initTheme();
    initSidebar();
    initToTop();
    initMark();
    initHomeProgress();
    initQuickSearch();
    initScrollSpy();
  });
})();
