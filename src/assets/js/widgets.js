/* Interactive laboratory framework.
   Small, dependency-free helpers for canvas plots, controls and simulation.
   Each figure registers itself in PSP.widgets under the id used by the
   data-widget attribute in lab.html and in the topic pages. */
(function () {
  "use strict";

  const W = (window.PSP = window.PSP || {});
  W.widgets = W.widgets || {};

  /* ---------------------------------------------------------- numerics */

  const num = {
    randn() {
      let u = 0, v = 0;
      while (u === 0) u = Math.random();
      while (v === 0) v = Math.random();
      return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
    },
    expo(rate) { return -Math.log(1 - Math.random()) / rate; },
    uniform(a, b) { return a + (b - a) * Math.random(); },
    poisson(lambda) {
      if (lambda > 30) {
        let v = Math.round(lambda + Math.sqrt(lambda) * num.randn());
        return Math.max(0, v);
      }
      let L = Math.exp(-lambda), k = 0, p = 1;
      do { k++; p *= Math.random(); } while (p > L);
      return k - 1;
    },
    gamma(shape, rate) {
      if (shape < 1) {
        const u = Math.random();
        return num.gamma(1 + shape, rate) * Math.pow(u, 1 / shape);
      }
      const d = shape - 1 / 3, c = 1 / Math.sqrt(9 * d);
      for (;;) {
        let x, v;
        do { x = num.randn(); v = 1 + c * x; } while (v <= 0);
        v = v * v * v;
        const u = Math.random();
        if (u < 1 - 0.0331 * x * x * x * x) return (d * v) / rate;
        if (Math.log(u) < 0.5 * x * x + d * (1 - v + Math.log(v))) return (d * v) / rate;
      }
    },
    beta(a, b) {
      const x = num.gamma(a, 1), y = num.gamma(b, 1);
      return x / (x + y);
    },
    binom(n, p) {
      let k = 0;
      for (let i = 0; i < n; i++) if (Math.random() < p) k++;
      return k;
    },
    mean(a) { return a.reduce((s, x) => s + x, 0) / a.length; },
    sd(a) {
      const m = num.mean(a);
      return Math.sqrt(a.reduce((s, x) => s + (x - m) * (x - m), 0) / Math.max(1, a.length - 1));
    },
    quantile(sorted, q) {
      const i = (sorted.length - 1) * q, lo = Math.floor(i), hi = Math.ceil(i);
      return sorted[lo] + (sorted[hi] - sorted[lo]) * (i - lo);
    },
  };
  W.num = num;

  /* --------------------------------------------------------- factorial */

  const fact = (() => {
    const t = [1];
    for (let i = 1; i <= 170; i++) t[i] = t[i - 1] * i;
    return (n) => t[n];
  })();
  const logFact = (() => {
    const t = [0];
    for (let i = 1; i <= 5000; i++) t[i] = t[i - 1] + Math.log(i);
    return (n) => t[Math.round(n)];
  })();
  const binomCoef = (n, k) => {
    if (k < 0 || k > n) return 0;
    if (n <= 170) return fact(n) / (fact(k) * fact(n - k));
    return Math.exp(logFact(n) - logFact(k) - logFact(n - k));
  };
  W.math = { fact, logFact, binom: binomCoef };

  /* -------------------------------------------------------- dom helpers */

  function h(tag, attrs, kids) {
    const el = document.createElement(tag);
    if (attrs) {
      Object.keys(attrs).forEach((k) => {
        if (k === "class") el.className = attrs[k];
        else if (k === "html") el.innerHTML = attrs[k];
        else if (k === "text") el.textContent = attrs[k];
        else if (k.startsWith("on")) el.addEventListener(k.slice(2), attrs[k]);
        else el.setAttribute(k, attrs[k]);
      });
    }
    (kids || []).forEach((c) => c && el.appendChild(c));
    return el;
  }

  function controls(container) {
    const row = h("div", { class: "ctl-row" });
    container.appendChild(row);
    return row;
  }

  /** Slider with live numeric readout. */
  function slider(row, label, min, max, step, value, onInput, fmt) {
    const out = h("output", { text: (fmt || ((v) => v))(value) });
    const input = h("input", {
      type: "range", min, max, step, value,
      oninput: () => {
        out.textContent = (fmt || ((v) => v))(Number(input.value));
        onInput(Number(input.value));
      },
    });
    row.appendChild(h("div", { class: "ctl" }, [h("label", { text: label }), input, out]));
    return input;
  }

  function select(row, label, options, value, onChange) {
    const sel = h("select", { onchange: () => onChange(sel.value) });
    options.forEach(([v, t]) => {
      const o = h("option", { value: v, text: t });
      if (v === value) o.selected = true;
      sel.appendChild(o);
    });
    row.appendChild(h("div", { class: "ctl" }, [h("label", { text: label }), sel]));
    return sel;
  }

  function button(row, text, onClick) {
    const b = h("button", { class: "btn btn-small", type: "button", text, onclick: onClick });
    row.appendChild(h("div", { class: "ctl ctl-btns" }, [b]));
    return b;
  }

  function statBox(container) {
    const el = h("div", { class: "w-stat" });
    container.appendChild(el);
    return {
      set(pairs) {
        el.innerHTML = pairs
          .map(([k, v]) => "<span>" + k + ": <b>" + v + "</b></span>")
          .join("");
      },
    };
  }

  /* ------------------------------------------------------------ canvas */

  function canvas(container, height) {
    const c = h("canvas", { width: 720, height: height || 300 });
    c.style.width = "100%";
    container.appendChild(c);
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const cssW = 720, cssH = height || 300;
    c.width = cssW * dpr;
    c.height = cssH * dpr;
    const ctx = c.getContext("2d");
    ctx.scale(dpr, dpr);
    return { el: c, ctx, w: cssW, h: cssH };
  }

  function theme() {
    const dark = document.documentElement.dataset.theme === "dark";
    return {
      fg: dark ? "#e8e5df" : "#1b1a18",
      muted: dark ? "#9a958c" : "#6c6862",
      grid: dark ? "#2c313a" : "#e4dfd4",
      axis: dark ? "#3b4149" : "#c9c3b5",
      accent: dark ? "#9ba0e8" : "#33356e",
      accent2: dark ? "#e0b26a" : "#8a5a12",
      good: dark ? "#7fc9ac" : "#1f6b52",
      bad: dark ? "#e79b92" : "#8c2f2f",
      fill: dark ? "rgba(155,160,232,.28)" : "rgba(51,53,110,.18)",
      fill2: dark ? "rgba(224,178,106,.35)" : "rgba(138,90,18,.22)",
    };
  }

  /** Axis frame with linear scales and optional grid. */
  function frame(g, box, opts) {
    const t = theme();
    const { ctx } = g;
    const pad = { l: 48, r: 14, t: 12, b: 30 };
    const plot = {
      x: pad.l, y: pad.t,
      w: box.w - pad.l - pad.r, h: box.h - pad.t - pad.b,
    };
    const X = (v) => plot.x + ((v - opts.xmin) / (opts.xmax - opts.xmin)) * plot.w;
    const Y = (v) => plot.y + plot.h - ((v - opts.ymin) / (opts.ymax - opts.ymin)) * plot.h;

    ctx.clearRect(0, 0, box.w, box.h);
    ctx.strokeStyle = t.grid;
    ctx.lineWidth = 1;
    ctx.font = "11px ui-sans-serif, system-ui, sans-serif";
    ctx.fillStyle = t.muted;

    const nx = opts.nx || 6, ny = opts.ny || 4;
    for (let i = 0; i <= nx; i++) {
      const v = opts.xmin + ((opts.xmax - opts.xmin) * i) / nx;
      const px = X(v);
      ctx.beginPath(); ctx.moveTo(px, plot.y); ctx.lineTo(px, plot.y + plot.h); ctx.stroke();
      ctx.textAlign = "center";
      ctx.fillText(opts.xfmt ? opts.xfmt(v) : v.toFixed(2), px, box.h - 10);
    }
    for (let i = 0; i <= ny; i++) {
      const v = opts.ymin + ((opts.ymax - opts.ymin) * i) / ny;
      const py = Y(v);
      ctx.beginPath(); ctx.moveTo(plot.x, py); ctx.lineTo(plot.x + plot.w, py); ctx.stroke();
      ctx.textAlign = "right";
      ctx.fillText(opts.yfmt ? opts.yfmt(v) : v.toFixed(2), plot.x - 6, py + 4);
    }
    ctx.strokeStyle = t.axis;
    ctx.beginPath();
    ctx.moveTo(plot.x, plot.y);
    ctx.lineTo(plot.x, plot.y + plot.h);
    ctx.lineTo(plot.x + plot.w, plot.y + plot.h);
    ctx.stroke();

    if (opts.xlabel) {
      ctx.textAlign = "center";
      ctx.fillStyle = t.muted;
      ctx.fillText(opts.xlabel, plot.x + plot.w / 2, box.h - 1);
    }
    return { X, Y, plot, t, ctx };
  }

  function line(fr, f, opts) {
    const { ctx, plot, t } = fr;
    const n = opts && opts.n ? opts.n : 260;
    ctx.beginPath();
    let started = false;
    for (let i = 0; i <= n; i++) {
      const xv = opts.xmin + ((opts.xmax - opts.xmin) * i) / n;
      const yv = f(xv);
      if (!isFinite(yv)) { started = false; continue; }
      const px = fr.X(xv), py = fr.Y(yv);
      if (!started) { ctx.moveTo(px, py); started = true; } else ctx.lineTo(px, py);
    }
    ctx.strokeStyle = (opts && opts.color) || t.accent;
    ctx.lineWidth = (opts && opts.width) || 2;
    ctx.stroke();
  }

  function bars(fr, values, opts) {
    const { ctx, plot, t } = fr;
    const n = values.length;
    const bw = plot.w / n;
    values.forEach((v, i) => {
      const px = fr.X(opts.x0 + (i + 0.5) * opts.step) - bw * (opts.gap || 0.36);
      const py = fr.Y(v);
      const base = fr.Y(0);
      ctx.fillStyle = (opts && opts.color) || t.fill;
      ctx.fillRect(px, py, bw * (1 - (opts.gap || 0.36) * 2), base - py);
      ctx.strokeStyle = (opts && opts.stroke) || t.accent;
      ctx.lineWidth = 1;
      ctx.strokeRect(px, py, bw * (1 - (opts.gap || 0.36) * 2), base - py);
    });
  }

  function histogram(fr, data, bins, xmin, xmax, opts) {
    const counts = new Array(bins).fill(0);
    const w = (xmax - xmin) / bins;
    data.forEach((v) => {
      const i = Math.floor((v - xmin) / w);
      if (i >= 0 && i < bins) counts[i]++;
    });
    const dens = counts.map((c) => c / (data.length * w));
    bars(fr, dens, { x0: xmin, step: w, gap: 0.12, color: (opts && opts.color), stroke: (opts && opts.stroke) });
    return dens;
  }

  function legend(g, items) {
    const ctx = g.ctx;
    ctx.font = "11px ui-sans-serif, system-ui, sans-serif";
    let x = 54;
    const y = 12;
    items.forEach((it) => {
      ctx.fillStyle = it.color;
      ctx.fillRect(x, y - 7, 10, 3);
      ctx.fillStyle = g.ctx.fillStyle;
      ctx.textAlign = "left";
      ctx.fillStyle = it.textColor || "#6c6862";
      ctx.fillText(it.label, x + 14, y);
      x += 18 + ctx.measureText(it.label).width;
    });
  }

  W.ui = { h, controls, slider, select, button, statBox, canvas, frame, line, bars, histogram, legend, theme };

  /* ------------------------------------------------------------ runner */

  function boot() {
    document.querySelectorAll(".widget[data-widget]").forEach((fig) => {
      const id = fig.dataset.widget;
      const body = fig.querySelector(".widget-body");
      const init = W.widgets[id];
      if (!body) return;
      if (!init) {
        body.innerHTML = '<p class="widget-loading">This figure is not available in the current build.</p>';
        return;
      }
      body.innerHTML = "";
      try {
        init(body, W);
      } catch (e) {
        body.innerHTML = '<p class="widget-loading">The figure could not start in this browser: ' + (e && e.message) + "</p>";
      }
    });
  }

  // Deferred scripts run while readyState is "interactive", i.e. after parsing
  // but before DOMContentLoaded. Register the listener in that case so that all
  // figure modules (loaded after this file) have registered before booting.
  if (document.readyState === "complete") boot();
  else document.addEventListener("DOMContentLoaded", boot);
})();
