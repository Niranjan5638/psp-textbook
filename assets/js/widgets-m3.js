/* Module 3 figures: joint densities, correlation, convolution, linear maps. */
(function () {
  "use strict";
  const W = window.PSP, ui = W.ui, num = W.num, D = W.dist;

  /* ------------------------------------------- bivariate normal heat map */
  W.widgets["m3-joint"] = function (body) {
    const row = ui.controls(body);
    let rho = 0.6, sx = 1, sy = 1;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);

    function joint(x, y) {
      const q = (x * x) / (sx * sx) - (2 * rho * x * y) / (sx * sy) + (y * y) / (sy * sy);
      return Math.exp(-q / (2 * (1 - rho * rho))) / (2 * Math.PI * sx * sy * Math.sqrt(1 - rho * rho));
    }

    function draw() {
      const { ctx, w, h } = g;
      const R = 3.2;
      const cell = 5;
      let peak = 0;
      for (let i = 0; i < w; i += cell) for (let j = 0; j < h; j += cell) peak = Math.max(peak, joint((i / w * 2 - 1) * R, (1 - j / h * 2) * R));
      ctx.clearRect(0, 0, w, h);
      for (let i = 0; i < w; i += cell) {
        for (let j = 0; j < h; j += cell) {
          const x = (i / w * 2 - 1) * R, y = (1 - j / h * 2) * R;
          const v = joint(x, y) / peak;
          if (v < 0.02) continue;
          ctx.fillStyle = "rgba(51,53,110," + (0.10 + 0.85 * v).toFixed(3) + ")";
          ctx.fillRect(i, j, cell, cell);
        }
      }
      const t = ui.theme();
      ctx.strokeStyle = t.axis; ctx.beginPath();
      ctx.moveTo(w / 2, 0); ctx.lineTo(w / 2, h);
      ctx.moveTo(0, h / 2); ctx.lineTo(w, h / 2); ctx.stroke();
      ctx.fillStyle = t.muted; ctx.font = "11px ui-sans-serif, system-ui, sans-serif";
      ctx.textAlign = "left";
      ctx.fillText("joint density f(x,y): N(0,0,σx,σy,ρ)", 8, 16);
      stat.set([
        ["ρ", rho.toFixed(2)],
        ["σx, σy", sx.toFixed(2) + ", " + sy.toFixed(2)],
        ["conditional mean of Y at x = 1", (rho * sy / sx).toFixed(3)],
        ["conditional variance of Y", (sy * sy * (1 - rho * rho)).toFixed(3)],
        ["marginal X", "N(0," + (sx * sx).toFixed(2) + ")"],
        ["marginal Y", "N(0," + (sy * sy).toFixed(2) + ")"],
      ]);
    }

    ui.slider(row, "ρ", -0.95, 0.95, 0.05, rho, (v) => { rho = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "σx", 0.4, 2, 0.05, sx, (v) => { sx = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "σy", 0.4, 2, 0.05, sy, (v) => { sy = v; draw(); }, (v) => v.toFixed(2));
    draw();
  };

  /* ------------------------------------------------ correlation scatter */
  W.widgets["m3-correlation"] = function (body) {
    const row = ui.controls(body);
    let rho = 0.7, nObs = 300, nonlinear = "no";
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);
    let pts = [];

    function sample() {
      pts = [];
      for (let i = 0; i < nObs; i++) {
        const z1 = num.randn(), z2 = num.randn();
        const x = z1;
        const y = nonlinear === "yes" ? x * x + 0.3 * z2 : rho * x + Math.sqrt(1 - rho * rho) * z2;
        pts.push([x, y]);
      }
    }

    function draw() {
      const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
      const mx = num.mean(xs), my = num.mean(ys);
      const sdx = num.sd(xs), sdy = num.sd(ys);
      let cov = 0;
      pts.forEach((p) => (cov += (p[0] - mx) * (p[1] - my)));
      cov /= pts.length - 1;
      const r = cov / (sdx * sdy);
      const lo = -4, hi = 4;
      const fr = ui.frame(g, g, { xmin: lo, xmax: hi, ymin: lo, ymax: hi, nx: 4, ny: 4, xfmt: (v) => v.toFixed(0), yfmt: (v) => v.toFixed(0), xlabel: "x" });
      const { ctx, t } = fr;
      pts.forEach((p) => {
        ctx.fillStyle = t.accent;
        ctx.globalAlpha = 0.5;
        ctx.beginPath();
        ctx.arc(fr.X(p[0]), fr.Y(p[1]), 2, 0, 2 * Math.PI);
        ctx.fill();
      });
      ctx.globalAlpha = 1;
      ui.line(fr, (x) => my + (cov / (sdx * sdx)) * (x - mx), { color: t.accent2, width: 2 });
      stat.set([
        ["sample correlation r", r.toFixed(4)],
        ["sample covariance", cov.toFixed(4)],
        ["slope of fitted line", (cov / (sdx * sdx)).toFixed(4)],
        ["r² (fraction explained)", (r * r).toFixed(4)],
        ["n", pts.length],
      ]);
    }

    ui.slider(row, "ρ (population)", -0.95, 0.95, 0.05, rho, (v) => { rho = v; sample(); draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "n", 20, 1000, 10, nObs, (v) => { nObs = v; sample(); draw(); });
    ui.select(row, "relationship", [["no", "linear"], ["yes", "quadratic (r ≈ 0)"]], nonlinear, (v) => { nonlinear = v; sample(); draw(); });
    sample(); draw();
  };

  /* ------------------------------------------------------ convolution view */
  W.widgets["m3-convolution"] = function (body) {
    const row = ui.controls(body);
    let fam = "uniform", k = 2;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);
    const N = 60000;
    let sums = [];

    function one() {
      if (fam === "uniform") return Math.random();
      if (fam === "exponential") return num.expo(1);
      if (fam === "normal") return num.randn();
      return num.poisson(3);
    }
    function resample() {
      sums = [];
      for (let i = 0; i < N; i++) {
        let s = 0;
        for (let j = 0; j < k; j++) s += one();
        sums.push(s);
      }
    }
    function draw() {
      const lo = Math.min(...sums), hi = Math.max(...sums);
      const bins = 70;
      const counts = new Array(bins).fill(0);
      sums.forEach((s) => {
        const i = Math.floor(((s - lo) / (hi - lo + 1e-9)) * bins);
        if (i >= 0 && i < bins) counts[i]++;
      });
      const w = (hi - lo) / bins;
      const dens = counts.map((c) => c / (N * w));
      const fr = ui.frame(g, g, {
        xmin: lo, xmax: hi, ymin: 0, ymax: Math.max(...dens) * 1.2,
        xfmt: (v) => v.toFixed(1), yfmt: (v) => v.toFixed(2), nx: 6, ny: 4, xlabel: "sum of " + k + " variables",
      });
      ui.bars(fr, dens, { x0: lo, step: w, gap: 0.1, color: fr.t.fill, stroke: fr.t.accent });
      // normal reference with matched mean and variance
      const m = num.mean(sums), s = num.sd(sums);
      ui.line(fr, (x) => D.dnorm(x, m, s), { color: fr.t.accent2, width: 2 });
      ui.legend(g, [
        { label: "simulated sum", color: fr.t.accent },
        { label: "normal with the same mean and variance", color: fr.t.accent2 },
      ]);
      stat.set([
        ["family", fam],
        ["number of summands k", k],
        ["sample mean", m.toFixed(4)],
        ["sample variance", (s * s).toFixed(4)],
        ["theoretical mean", (fam === "uniform" ? 0.5 : fam === "exponential" ? 1 : fam === "normal" ? 0 : 3) * k + ""],
        ["theoretical variance", (fam === "uniform" ? 1 / 12 : fam === "exponential" ? 1 : fam === "normal" ? 1 : 3) * k + ""],
      ]);
    }
    ui.select(row, "summand family", [["uniform", "Uniform(0,1)"], ["exponential", "Exp(1)"], ["normal", "N(0,1)"], ["poisson", "Poisson(3)"]], fam, (v) => { fam = v; resample(); draw(); });
    ui.slider(row, "number of summands k", 1, 12, 1, k, (v) => { k = v; resample(); draw(); });
    ui.button(row, "Resample", () => { resample(); draw(); });
    resample(); draw();
  };

  /* -------------------------------------------- Jacobian / linear map area */
  W.widgets["m3-jacobian"] = function (body) {
    const row = ui.controls(body);
    let a11 = 1.4, a12 = 0.6, a21 = 0.2, a22 = 0.9;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);
    let pts = [];
    for (let i = 0; i < 800; i++) pts.push([num.randn(), num.randn()]);

    function draw() {
      const det = a11 * a22 - a12 * a21;
      const mapped = pts.map(([x, y]) => [a11 * x + a12 * y, a21 * x + a22 * y]);
      const all = pts.concat(mapped);
      const R = Math.max(3, Math.max(...all.map((p) => Math.max(Math.abs(p[0]), Math.abs(p[1])))));
      const fr = ui.frame(g, g, { xmin: -R, xmax: R, ymin: -R, ymax: R, nx: 4, ny: 4, xfmt: (v) => v.toFixed(0), yfmt: (v) => v.toFixed(0), xlabel: "x" });
      const { ctx, t } = fr;
      pts.forEach((p) => { ctx.fillStyle = t.muted; ctx.globalAlpha = 0.35; ctx.beginPath(); ctx.arc(fr.X(p[0]), fr.Y(p[1]), 1.8, 0, 6.283); ctx.fill(); });
      mapped.forEach((p) => { ctx.fillStyle = t.accent; ctx.globalAlpha = 0.55; ctx.beginPath(); ctx.arc(fr.X(p[0]), fr.Y(p[1]), 1.8, 0, 6.283); ctx.fill(); });
      ctx.globalAlpha = 1;
      stat.set([
        ["matrix A", "[[" + a11.toFixed(1) + ", " + a12.toFixed(1) + "], [" + a21.toFixed(1) + ", " + a22.toFixed(1) + "]]"],
        ["det A", det.toFixed(4)],
        ["|det A| = volume scaling", Math.abs(det).toFixed(4)],
        ["covariance of Y = A X", "[[" + (a11 * a11 + a12 * a12).toFixed(2) + ", " + (a11 * a21 + a12 * a22).toFixed(2) + "], [" + (a11 * a21 + a12 * a22).toFixed(2) + ", " + (a21 * a21 + a22 * a22).toFixed(2) + "]]"],
        ["orientation", det < 0 ? "reversed (det < 0)" : "preserved"],
      ]);
    }
    ui.slider(row, "a11", -2, 2, 0.1, a11, (v) => { a11 = v; draw(); }, (v) => v.toFixed(1));
    ui.slider(row, "a12", -2, 2, 0.1, a12, (v) => { a12 = v; draw(); }, (v) => v.toFixed(1));
    ui.slider(row, "a21", -2, 2, 0.1, a21, (v) => { a21 = v; draw(); }, (v) => v.toFixed(1));
    ui.slider(row, "a22", -2, 2, 0.1, a22, (v) => { a22 = v; draw(); }, (v) => v.toFixed(1));
    draw();
  };
})();
