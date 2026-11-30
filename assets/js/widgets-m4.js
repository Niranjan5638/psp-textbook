/* Module 4 figures: law of large numbers, central limit theorem,
   Berry–Esseen error, and the convergence counterexamples. */
(function () {
  "use strict";
  const W = window.PSP, ui = W.ui, num = W.num, D = W.dist;

  const drawSample = (fam) => {
    if (fam === "uniform") return Math.random();
    if (fam === "exponential") return num.expo(1);
    if (fam === "bernoulli") return Math.random() < 0.3 ? 1 : 0;
    if (fam === "cauchy") return Math.tan(Math.PI * (Math.random() - 0.5));
    return num.randn();
  };

  /* -------------------------------------------------------- law of large numbers */
  W.widgets["m4-lln"] = function (body) {
    const row = ui.controls(body);
    let fam = "uniform", nMax = 400, reps = 6;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);

    function draw() {
      const truth = { uniform: 0.5, exponential: 1, bernoulli: 0.3, cauchy: NaN, normal: 0 }[fam];
      const paths = [];
      for (let r = 0; r < reps; r++) {
        const p = [];
        let s = 0;
        for (let i = 1; i <= nMax; i++) {
          s += drawSample(fam);
          p.push(s / i);
        }
        paths.push(p);
      }
      let lo = Infinity, hi = -Infinity;
      paths.forEach((p) => p.forEach((v) => { if (isFinite(v)) { lo = Math.min(lo, v); hi = Math.max(hi, v); } }));
      lo = Math.max(lo, -6); hi = Math.min(hi, 6);
      const fr = ui.frame(g, g, {
        xmin: 1, xmax: nMax, ymin: lo, ymax: hi,
        xfmt: (v) => v.toFixed(0), yfmt: (v) => v.toFixed(2), nx: 5, ny: 4, xlabel: "n (number of observations)",
      });
      const cols = [fr.t.accent, fr.t.accent2, fr.t.good, fr.t.bad, fr.t.muted, fr.t.accent];
      paths.forEach((p, i) => {
        ui.line(fr, (x) => p[Math.min(p.length - 1, Math.max(0, Math.round(x) - 1))], { color: cols[i % cols.length], width: 1.4, n: nMax });
      });
      if (isFinite(truth)) ui.line(fr, () => truth, { color: fr.t.bad, width: 1.2 });
      const last = paths.map((p) => p[p.length - 1]);
      stat.set([
        ["family", fam],
        ["theoretical mean", isFinite(truth) ? truth : "does not exist (Cauchy)"],
        ["final averages", last.map((v) => v.toFixed(3)).join(", ")],
        ["spread of final averages", num.sd(last).toFixed(4)],
        ["1/√n at n = " + nMax, (1 / Math.sqrt(nMax)).toFixed(4)],
      ]);
    }

    ui.select(row, "family", [["uniform", "Uniform(0,1)"], ["exponential", "Exp(1)"], ["bernoulli", "Bernoulli(0.3)"], ["normal", "N(0,1)"], ["cauchy", "Cauchy (no mean)"]], fam, (v) => { fam = v; draw(); });
    ui.slider(row, "n (max)", 50, 3000, 50, nMax, (v) => { nMax = v; draw(); });
    ui.slider(row, "independent paths", 1, 8, 1, reps, (v) => { reps = v; draw(); });
    ui.button(row, "Resample", draw);
    draw();
  };

  /* ------------------------------------------------------------- CLT */
  W.widgets["m4-clt"] = function (body) {
    const row = ui.controls(body);
    let fam = "exponential", nSum = 5, reps = 4000, overlay = "yes";
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);

    function draw() {
      const means = [];
      for (let r = 0; r < reps; r++) {
        let s = 0;
        for (let i = 0; i < nSum; i++) s += drawSample(fam);
        means.push(s);
      }
      const m = num.mean(means), s = num.sd(means);
      const z = means.map((v) => (v - m) / s);
      const lo = -4, hi = 4, bins = 50;
      const counts = new Array(bins).fill(0);
      z.forEach((v) => {
        const i = Math.floor(((v - lo) / (hi - lo)) * bins);
        if (i >= 0 && i < bins) counts[i]++;
      });
      const w = (hi - lo) / bins;
      const dens = counts.map((c) => c / (reps * w));
      const fr = ui.frame(g, g, {
        xmin: lo, xmax: hi, ymin: 0, ymax: Math.max(0.45, Math.max(...dens) * 1.15),
        xfmt: (v) => v.toFixed(1), yfmt: (v) => v.toFixed(2), nx: 8, ny: 4, xlabel: "standardised sum",
      });
      ui.bars(fr, dens, { x0: lo, step: w, gap: 0.1, color: fr.t.fill, stroke: fr.t.accent });
      if (overlay === "yes") ui.line(fr, (x) => D.dnorm(x, 0, 1), { color: fr.t.accent2, width: 2 });
      ui.legend(g, [
        { label: "simulated standardised sums", color: fr.t.accent },
        ...(overlay === "yes" ? [{ label: "N(0,1) density", color: fr.t.accent2 }] : []),
      ]);
      // Kolmogorov distance to the normal
      const sorted = z.slice().sort((a, b) => a - b);
      let ks = 0;
      sorted.forEach((v, i) => {
        ks = Math.max(ks, Math.abs((i + 1) / z.length - D.pnorm(v, 0, 1)), Math.abs(i / z.length - D.pnorm(v, 0, 1)));
      });
      stat.set([
        ["summand family", fam],
        ["n per sum", nSum],
        ["replications", reps],
        ["sample skewness of the sums", (num.mean(z.map((v) => Math.pow(v, 3)))).toFixed(3)],
        ["Kolmogorov distance to N(0,1)", ks.toFixed(4)],
        ["expected scale 1/√n", (1 / Math.sqrt(nSum)).toFixed(4)],
      ]);
    }

    ui.select(row, "summand family", [["uniform", "Uniform(0,1)"], ["exponential", "Exp(1)"], ["bernoulli", "Bernoulli(0.3)"], ["normal", "N(0,1)"]], fam, (v) => { fam = v; draw(); });
    ui.slider(row, "n (summands per sum)", 1, 40, 1, nSum, (v) => { nSum = v; draw(); });
    ui.slider(row, "replications", 500, 8000, 500, reps, (v) => { reps = v; draw(); });
    ui.select(row, "normal overlay", [["yes", "yes"], ["no", "no"]], overlay, (v) => { overlay = v; draw(); });
    ui.button(row, "Resample", draw);
    draw();
  };

  /* ------------------------------------------------------ Berry–Esseen */
  W.widgets["m4-berry-esseen"] = function (body) {
    const row = ui.controls(body);
    let nn = 20, p = 0.2;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);

    function exactCdf(k) {
      let s = 0;
      for (let j = 0; j <= k; j++) s += D.dbinom(j, nn, p);
      return s;
    }

    function draw() {
      const mu = nn * p, sd = Math.sqrt(nn * p * (1 - p));
      const ks = [];
      const xs = [];
      for (let k = 0; k <= nn; k++) {
        const x = (k + 0.5 - mu) / sd;
        xs.push(x);
        ks.push(Math.abs(exactCdf(k) - D.pnorm(x, 0, 1)));
      }
      const err = Math.max(...ks);
      // Berry–Esseen bound
      const rho = nn * (p * Math.pow(1 - p, 3) + (1 - p) * Math.pow(p, 3));
      const bound = 0.4748 * rho / Math.pow(sd, 3);
      const fr = ui.frame(g, g, {
        xmin: -3.5, xmax: 3.5, ymin: 0, ymax: Math.max(0.12, err * 1.4),
        xfmt: (v) => v.toFixed(1), yfmt: (v) => v.toFixed(3), nx: 7, ny: 4, xlabel: "standardised k",
      });
      ui.line(fr, (x) => {
        let best = 0, bi = 0;
        xs.forEach((v, i) => { if (Math.abs(v - x) < Math.abs(xs[bi] - x)) bi = i; });
        best = ks[bi];
        return best;
      }, { color: fr.t.accent, width: 2 });
      ui.line(fr, () => bound, { color: fr.t.accent2, width: 1.6 });
      ui.legend(g, [
        { label: "actual |F_n(x) − Φ(x)| at lattice points", color: fr.t.accent },
        { label: "Berry–Esseen bound Cρ/(σ³√n)", color: fr.t.accent2 },
      ]);
      stat.set([
        ["n, p", nn + ", " + p.toFixed(2)],
        ["max actual error", err.toFixed(4)],
        ["Berry–Esseen bound", bound.toFixed(4)],
        ["ratio bound / actual", (bound / Math.max(err, 1e-9)).toFixed(2)],
        ["skewness ρ/σ³", (rho / Math.pow(sd, 3)).toFixed(3)],
        ["at n = " + nn, "rate 1/√n = " + (1 / Math.sqrt(nn)).toFixed(3)],
      ]);
    }

    ui.slider(row, "n", 5, 200, 1, nn, (v) => { nn = v; draw(); });
    ui.slider(row, "p", 0.02, 0.5, 0.01, p, (v) => { p = v; draw(); }, (v) => v.toFixed(2));
    draw();
  };

  /* ------------------------------------- modes of convergence (sequences) */
  W.widgets["m4-modes"] = function (body) {
    const row = ui.controls(body);
    let kind = "spike";
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 260);

    function draw() {
      const N = 60;
      const vals = [];
      for (let i = 1; i <= N; i++) {
        if (kind === "spike") vals.push(1);
        else if (kind === "decay") vals.push(1 / i);
        else if (kind === "sqrt") vals.push(1 / Math.sqrt(i));
        else vals.push(i); // diverging
      }
      const fr = ui.frame(g, g, {
        xmin: 1, xmax: N, ymin: 0, ymax: Math.max(...vals) * 1.1,
        xfmt: (v) => v.toFixed(0), yfmt: (v) => v.toFixed(2), nx: 6, ny: 4, xlabel: "n",
      });
      ui.line(fr, (x) => vals[Math.min(N - 1, Math.max(0, Math.round(x) - 1))], { color: fr.t.accent, width: 2, n: N * 4 });
      const pDev = (eps) => vals.filter((v) => v > eps).length / N;
      stat.set([
        ["sequence", kind === "spike" ? "Xₙ = 1 (all n)" : kind === "decay" ? "Xₙ = 1/n" : kind === "sqrt" ? "Xₙ = 1/√n" : "Xₙ = n"],
        ["fraction with Xₙ > 0.5", (pDev(0.5) * 100).toFixed(1) + "%"],
        ["fraction with Xₙ > 0.1", (pDev(0.1) * 100).toFixed(1) + "%"],
        ["last value", vals[vals.length - 1].toFixed(3)],
        ["limit", kind === "diverging" ? "∞" : "0"],
      ]);
    }
    ui.select(row, "sequence", [["decay", "Xₙ = 1/n"], ["sqrt", "Xₙ = 1/√n"], ["spike", "Xₙ = 1"], ["diverging", "Xₙ = n"]], kind, (v) => { kind = v; draw(); });
    draw();
  };
})();
