/* Module 2 figures: mass and density functions, distribution functions,
   transformations, and comparison of families. */
(function () {
  "use strict";
  const W = window.PSP, ui = W.ui, num = W.num;

  /* ------------------------------------------------ distribution library */
  const erf = (x) => {
    const s = Math.sign(x); x = Math.abs(x);
    const t = 1 / (1 + 0.3275911 * x);
    const y = 1 - ((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
    return s * y;
  };
  const logGamma = (z) => {
    const g = [676.5203681218851, -1259.1392167224028, 771.32342877765313,
      -176.61502916214059, 12.507343278686905, -0.13857109526572012,
      9.9843695780195716e-6, 1.5056327351493116e-7];
    if (z < 0.5) return Math.log(Math.PI / Math.sin(Math.PI * z)) - logGamma(1 - z);
    z -= 1;
    let x = 0.99999999999980993;
    for (let i = 0; i < g.length; i++) x += g[i] / (z + i + 1);
    const t = z + g.length - 0.5;
    return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(x);
  };

  const D = {
    dbinom: (k, nn, p) => (k < 0 || k > nn ? 0 : W.math.binom(nn, k) * Math.pow(p, k) * Math.pow(1 - p, nn - k)),
    dpois: (k, l) => (k < 0 ? 0 : Math.exp(-l + k * Math.log(l) - W.math.logFact(k))),
    dgeom: (k, p) => (k < 1 ? 0 : Math.pow(1 - p, k - 1) * p),
    dnorm: (x, m, s) => Math.exp(-((x - m) * (x - m)) / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI)),
    pnorm: (x, m, s) => 0.5 * (1 + erf((x - m) / (s * Math.SQRT2))),
    dexp: (x, r) => (x < 0 ? 0 : r * Math.exp(-r * x)),
    pexp: (x, r) => (x < 0 ? 0 : 1 - Math.exp(-r * x)),
    dgamma: (x, a, r) => (x <= 0 ? 0 : Math.exp(a * Math.log(r) - logGamma(a) + (a - 1) * Math.log(x) - r * x)),
    dunif: (x, a, b) => (x < a || x > b ? 0 : 1 / (b - a)),
    dbeta: (x, a, b) => (x <= 0 || x >= 1 ? 0 : Math.exp((a - 1) * Math.log(x) + (b - 1) * Math.log(1 - x) - (logGamma(a) + logGamma(b) - logGamma(a + b)))),
  };
  // cumulative integration for continuous densities
  const cdfFromPdf = (f, xmin, xmax, steps) => {
    steps = steps || 800;
    const dx = (xmax - xmin) / steps, acc = new Float64Array(steps + 1);
    let s = 0;
    for (let i = 1; i <= steps; i++) {
      const x0 = xmin + (i - 1) * dx, x1 = xmin + i * dx;
      s += (f(x0) + f(x1)) * dx / 2;
      acc[i] = s;
    }
    return (x) => {
      if (x <= xmin) return 0;
      if (x >= xmax) return 1;
      const i = (x - xmin) / dx, lo = Math.floor(i), t = i - lo;
      return acc[lo] + (acc[Math.min(steps, lo + 1)] - acc[lo]) * t;
    };
  };
  W.dist = D;
  W.dist.cdfFromPdf = cdfFromPdf;
  W.dist.logGamma = logGamma;

  /* ------------------------------------------- discrete pmf/cdf explorer */
  W.widgets["m2-pmf"] = function (body) {
    const row = ui.controls(body);
    let fam = "binom", nn = 20, p = 0.3, lam = 4, showCdf = "yes";
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);

    function pmf(k) {
      if (fam === "binom") return D.dbinom(k, nn, p);
      if (fam === "pois") return D.dpois(k, lam);
      return D.dgeom(k, Math.max(p, 0.01));
    }
    function params() {
      if (fam === "binom") return { mean: nn * p, varr: nn * p * (1 - p), max: Math.min(nn, Math.ceil(nn * p + 4 * Math.sqrt(nn * p * (1 - p)) + 2)) };
      if (fam === "pois") return { mean: lam, varr: lam, max: Math.ceil(lam + 4 * Math.sqrt(lam) + 3) };
      const q = Math.max(p, 0.01);
      return { mean: 1 / q, varr: (1 - q) / (q * q), max: Math.ceil(6 / q) };
    }

    function draw() {
      const pr = params();
      const kmax = Math.max(4, pr.max);
      const vals = [];
      for (let k = fam === "geom" ? 1 : 0; k <= kmax; k++) vals.push(pmf(k));
      let cum = [], s = 0;
      vals.forEach((v) => { s += v; cum.push(s); });
      const ymax = Math.max(...vals, ...(showCdf === "yes" ? cum : [0])) * 1.15;
      const fr = ui.frame(g, g, {
        xmin: 0, xmax: kmax + 1, ymin: 0, ymax,
        xfmt: (v) => (Number.isInteger(v) ? String(v) : ""), yfmt: (v) => v.toFixed(2),
        nx: Math.min(10, kmax + 1), ny: 4, xlabel: "k",
      });
      const offset = fam === "geom" ? 1 : 0;
      ui.bars(fr, vals, { x0: offset, step: 1, gap: 0.3, color: fr.t.fill, stroke: fr.t.accent });
      if (showCdf === "yes") {
        ui.line(fr, (x) => {
          const i = Math.round(x) - offset;
          return i < 0 ? 0 : cum[Math.min(cum.length - 1, i)];
        }, { color: fr.t.accent2, width: 2, n: kmax * 12 });
      }
      ui.legend(g, [
        { label: "P(X = k)", color: fr.t.accent },
        ...(showCdf === "yes" ? [{ label: "F(k) = P(X ≤ k)", color: fr.t.accent2 }] : []),
      ]);
      const mean = vals.reduce((a, v, i) => a + v * (i + offset), 0);
      const m2 = vals.reduce((a, v, i) => a + v * Math.pow(i + offset, 2), 0);
      stat.set([
        ["family", fam === "binom" ? "binomial(n,p)" : fam === "pois" ? "Poisson(λ)" : "geometric(p)"],
        ["E[X] (summed)", mean.toFixed(4)],
        ["E[X] (formula)", pr.mean.toFixed(4)],
        ["Var (summed)", (m2 - mean * mean).toFixed(4)],
        ["Var (formula)", pr.varr.toFixed(4)],
        ["F(kmax)", cum[cum.length - 1].toFixed(4)],
      ]);
    }

    ui.select(row, "family", [["binom", "binomial"], ["pois", "Poisson"], ["geom", "geometric"]], fam, (v) => { fam = v; draw(); });
    ui.slider(row, "n (binomial)", 1, 60, 1, nn, (v) => { nn = v; draw(); });
    ui.slider(row, "p (binomial/geometric)", 0.02, 0.98, 0.01, p, (v) => { p = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "λ (Poisson)", 0.2, 20, 0.2, lam, (v) => { lam = v; draw(); }, (v) => v.toFixed(1));
    ui.select(row, "show CDF", [["yes", "yes"], ["no", "no"]], showCdf, (v) => { showCdf = v; draw(); });
    draw();
  };

  /* ------------------------------------------- continuous density explorer */
  W.widgets["m2-density"] = function (body) {
    const row = ui.controls(body);
    let fam = "normal", m = 0, s = 1, rate = 1, shape = 2, a = 0, b = 1;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);

    function pdf(x) {
      if (fam === "normal") return D.dnorm(x, m, s);
      if (fam === "exp") return D.dexp(x, rate);
      if (fam === "gamma") return D.dgamma(x, shape, rate);
      return D.dunif(x, a, b);
    }
    function range() {
      if (fam === "normal") return [m - 4 * s, m + 4 * s];
      if (fam === "exp") return [0, 6 / rate];
      if (fam === "gamma") return [0, (shape + 4 * Math.sqrt(shape)) / rate];
      return [a - 0.2 * (b - a), b + 0.2 * (b - a)];
    }

    function draw() {
      const [lo, hi] = range();
      const cdf = cdfFromPdf(pdf, lo, hi, 1200);
      const peak = Math.max(0.001, ...[...Array(200)].map((_, i) => pdf(lo + (hi - lo) * i / 199)));
      const fr = ui.frame(g, g, {
        xmin: lo, xmax: hi, ymin: 0, ymax: peak * 1.18,
        xfmt: (v) => v.toFixed(1), yfmt: (v) => v.toFixed(2), nx: 6, ny: 4, xlabel: "x",
      });
      ui.line(fr, pdf, { color: fr.t.accent, width: 2 });
      ui.line(fr, (x) => cdf(x) * peak * 1.1, { color: fr.t.accent2, width: 1.6, n: 400 });
      ui.legend(g, [
        { label: "density f(x)", color: fr.t.accent },
        { label: "F(x), scaled to the axis", color: fr.t.accent2 },
      ]);
      const q = (u) => {
        let lo2 = lo, hi2 = hi;
        for (let i = 0; i < 60; i++) {
          const mid = (lo2 + hi2) / 2;
          if (cdf(mid) < u) lo2 = mid; else hi2 = mid;
        }
        return (lo2 + hi2) / 2;
      };
      const med = q(0.5);
      stat.set([
        ["family", fam],
        ["median", med.toFixed(4)],
        ["F(median)", cdf(med).toFixed(4)],
        ["F(mean)", fam === "normal" ? cdf(m).toFixed(4) : "—"],
        ["peak density", peak.toFixed(4)],
        ["IQR", (q(0.75) - q(0.25)).toFixed(4)],
      ]);
    }

    ui.select(row, "family", [["normal", "normal"], ["exp", "exponential"], ["gamma", "gamma"], ["unif", "uniform"]], fam, (v) => { fam = v; draw(); });
    ui.slider(row, "μ (normal)", -4, 4, 0.1, m, (v) => { m = v; draw(); }, (v) => v.toFixed(1));
    ui.slider(row, "σ (normal)", 0.2, 3, 0.05, s, (v) => { s = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "rate λ", 0.1, 5, 0.05, rate, (v) => { rate = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "shape α (gamma)", 0.3, 10, 0.1, shape, (v) => { shape = v; draw(); }, (v) => v.toFixed(1));
    ui.slider(row, "a (uniform)", -3, 2, 0.1, a, (v) => { a = v; draw(); }, (v) => v.toFixed(1));
    ui.slider(row, "b (uniform)", -1, 4, 0.1, b, (v) => { b = v; draw(); }, (v) => v.toFixed(1));
    draw();
  };

  /* -------------------------------------------------- transformation view */
  W.widgets["m2-transform"] = function (body) {
    const row = ui.controls(body);
    let kind = "square", shift = 0;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);
    const N = 20000;
    let xs = [];
    const reseed = () => { xs = Array.from({ length: N }, () => num.randn()); };
    reseed();

    const gfun = (x) => {
      if (kind === "square") return x * x;
      if (kind === "exp") return Math.exp(x);
      if (kind === "abs") return Math.abs(x);
      return 2 * x + shift;
    };

    function draw() {
      const ys = xs.map(gfun);
      const lo = Math.min(...ys), hi = Math.max(...ys);
      const bins = 60;
      const counts = new Array(bins).fill(0);
      ys.forEach((y) => {
        const i = Math.floor(((y - lo) / (hi - lo + 1e-9)) * bins);
        if (i >= 0 && i < bins) counts[i]++;
      });
      const w = (hi - lo) / bins;
      const dens = counts.map((c) => c / (N * w));
      const ymax = Math.max(...dens) * 1.2;
      const fr = ui.frame(g, g, {
        xmin: lo, xmax: hi, ymin: 0, ymax,
        xfmt: (v) => v.toFixed(1), yfmt: (v) => v.toFixed(2), nx: 6, ny: 4, xlabel: "y = g(x)",
      });
      ui.bars(fr, dens, { x0: lo, step: w, gap: 0.12, color: fr.t.fill, stroke: fr.t.accent });
      stat.set([
        ["transformation", kind === "square" ? "Y = X²" : kind === "exp" ? "Y = e^X (log-normal)" : kind === "abs" ? "Y = |X| (folded normal)" : "Y = 2X + c"],
        ["E[Y] (sample)", num.mean(ys).toFixed(4)],
        ["sd[Y] (sample)", num.sd(ys).toFixed(4)],
        ["min / max", lo.toFixed(3) + " / " + hi.toFixed(3)],
        ["theory note", kind === "square" ? "Y ~ χ²₁; E[Y] = 1" : kind === "exp" ? "E[Y] = e^{1/2} ≈ 1.6487" : kind === "abs" ? "E[Y] = √(2/π) ≈ 0.7979" : "E[Y] = c"],
      ]);
    }

    ui.select(row, "transformation", [["square", "Y = X²"], ["exp", "Y = e^X"], ["abs", "Y = |X|"], ["linear", "Y = 2X + c"]], kind, (v) => { kind = v; draw(); });
    ui.slider(row, "c (linear only)", -3, 3, 0.1, shift, (v) => { shift = v; draw(); }, (v) => v.toFixed(1));
    ui.button(row, "Resample", () => { reseed(); draw(); });
    draw();
  };

  /* --------------------------------------------------- family comparison */
  W.widgets["m2-compare"] = function (body) {
    const row = ui.controls(body);
    let which = ["normal", "gamma", "beta"];
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 280);
    const curves = {
      normal: { f: (x) => D.dnorm(x, 0, 1), lo: -4, hi: 4, label: "N(0,1)", mean: 0, varr: 1 },
      gamma: { f: (x) => D.dgamma(x, 2, 1), lo: 0, hi: 9, label: "Gamma(2,1)", mean: 2, varr: 2 },
      beta: { f: (x) => D.dbeta(x, 2, 5), lo: 0, hi: 1, label: "Beta(2,5)", mean: 2 / 7, varr: (10) / (49 * 8) },
      exp: { f: (x) => D.dexp(x, 1), lo: 0, hi: 6, label: "Exp(1)", mean: 1, varr: 1 },
      chi: { f: (x) => D.dgamma(x, 2, 0.5), lo: 0, hi: 16, label: "χ²₄", mean: 4, varr: 8 },
    };
    function draw() {
      const list = which.map((k) => curves[k]);
      const lo = Math.min(...list.map((c) => c.lo)), hi = Math.max(...list.map((c) => c.hi));
      let ymax = 0;
      list.forEach((c) => { for (let i = 0; i <= 100; i++) ymax = Math.max(ymax, c.f(lo + (hi - lo) * i / 100)); });
      const fr = ui.frame(g, g, {
        xmin: lo, xmax: hi, ymin: 0, ymax: ymax * 1.15,
        xfmt: (v) => v.toFixed(1), yfmt: (v) => v.toFixed(2), nx: 6, ny: 4, xlabel: "x",
      });
      const cols = [fr.t.accent, fr.t.accent2, fr.t.good];
      list.forEach((c, i) => ui.line(fr, c.f, { color: cols[i], width: 2 }));
      ui.legend(g, list.map((c, i) => ({ label: c.label, color: cols[i] })));
      stat.set(list.flatMap((c) => [[c.label + " mean", c.mean.toFixed(3)], [c.label + " var", c.varr.toFixed(3)]]));
    }
    which.forEach((k, i) => {
      ui.select(row, "curve " + (i + 1), [["normal", "N(0,1)"], ["gamma", "Gamma(2,1)"], ["beta", "Beta(2,5)"], ["exp", "Exp(1)"], ["chi", "χ²₄"]], k, (v) => { which[i] = v; draw(); });
    });
    draw();
  };
})();
