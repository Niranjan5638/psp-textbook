/* Module 5 figures: Markov chains, stationary distributions,
   Poisson processes, inter-arrival times, non-homogeneous intensity. */
(function () {
  "use strict";
  const W = window.PSP, ui = W.ui, num = W.num, D = W.dist;

  /* ------------------------------------------------- Markov chain stepper */
  W.widgets["m5-markov"] = function (body) {
    const row = ui.controls(body);
    let p12 = 0.3, p13 = 0.2, p21 = 0.4, p23 = 0.1, p31 = 0.5, p32 = 0.3;
    let steps = 60, start = 0;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 260);

    function matrix() {
      const P = [
        [1 - p12 - p13, p12, p13],
        [p21, 1 - p21 - p23, p23],
        [p31, p32, 1 - p31 - p32],
      ];
      return P.map((r) => {
        const s = r.reduce((a, b) => a + Math.max(0, b), 0);
        return r.map((v) => Math.max(0, v) / (s || 1));
      });
    }
    function stationary(P) {
      let pi = [1 / 3, 1 / 3, 1 / 3];
      for (let it = 0; it < 500; it++) {
        const next = [0, 0, 0];
        for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) next[j] += pi[i] * P[i][j];
        pi = next;
      }
      return pi;
    }

    function draw() {
      const P = matrix();
      const pi = stationary(P);
      // simulate one path
      let s = start;
      const path = [s];
      const occ = [0, 0, 0];
      occ[s]++;
      for (let t = 0; t < steps; t++) {
        const u = Math.random();
        let acc = 0, nxt = 2;
        for (let j = 0; j < 3; j++) { acc += P[s][j]; if (u <= acc) { nxt = j; break; } }
        s = nxt; path.push(s); occ[s]++;
      }
      const fr = ui.frame(g, g, {
        xmin: 0, xmax: steps, ymin: -0.4, ymax: 2.4,
        xfmt: (v) => v.toFixed(0), yfmt: (v) => (Number.isInteger(v) ? "state " + v : ""), nx: 6, ny: 3,
        xlabel: "time step",
      });
      const { ctx, t } = fr;
      ctx.strokeStyle = t.accent; ctx.lineWidth = 1.6;
      ctx.beginPath();
      path.forEach((v, i) => (i ? ctx.lineTo(fr.X(i), fr.Y(v)) : ctx.moveTo(fr.X(i), fr.Y(v))));
      ctx.stroke();
      ctx.fillStyle = t.accent;
      path.forEach((v, i) => { if (i % 3 === 0) { ctx.beginPath(); ctx.arc(fr.X(i), fr.Y(v), 2.2, 0, 6.283); ctx.fill(); } });

      const emp = occ.map((c) => c / path.length);
      stat.set([
        ["transition matrix", P.map((r) => r.map((v) => v.toFixed(2)).join(" ")).join(" | ")],
        ["stationary π", pi.map((v) => v.toFixed(3)).join(", ")],
        ["empirical occupancy", emp.map((v) => v.toFixed(3)).join(", ")],
        ["max |empirical − π|", Math.max(...emp.map((v, i) => Math.abs(v - pi[i]))).toFixed(3)],
        ["πP − π (should be 0)", pi.map((_, j) => (pi.reduce((a, v, i) => a + v * P[i][j], 0) - pi[j]).toFixed(6)).join(", ")],
      ]);
    }

    ui.slider(row, "p₁₂", 0, 1, 0.02, p12, (v) => { p12 = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "p₁₃", 0, 1, 0.02, p13, (v) => { p13 = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "p₂₁", 0, 1, 0.02, p21, (v) => { p21 = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "p₂₃", 0, 1, 0.02, p23, (v) => { p23 = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "p₃₁", 0, 1, 0.02, p31, (v) => { p31 = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "p₃₂", 0, 1, 0.02, p32, (v) => { p32 = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "steps", 10, 400, 10, steps, (v) => { steps = v; draw(); });
    ui.select(row, "start state", [["0", "1"], ["1", "2"], ["2", "3"]], String(start), (v) => { start = Number(v); draw(); });
    ui.button(row, "Resimulate", draw);
    draw();
  };

  /* ------------------------------------------------ stationary calculator */
  W.widgets["m5-stationary"] = function (body) {
    const row = ui.controls(body);
    let a = 0.8, b = 0.3; // 2-state: P = [[a,1-a],[1-b,b]]
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 260);

    function draw() {
      const P = [[a, 1 - a], [1 - b, b]];
      const pi = [(1 - b) / (2 - a - b), (1 - a) / (2 - a - b)];
      const lambda2 = a + b - 1;
      // convergence of p11^(n)
      const series = [];
      let p11 = 1;
      for (let nn = 0; nn <= 40; nn++) {
        series.push(p11);
        const p01 = 1 - p11;
        p11 = p11 * a + p01 * (1 - b);
      }
      const fr = ui.frame(g, g, {
        xmin: 0, xmax: 40, ymin: 0, ymax: 1,
        xfmt: (v) => v.toFixed(0), yfmt: (v) => v.toFixed(2), nx: 8, ny: 4, xlabel: "n",
      });
      ui.line(fr, (x) => series[Math.min(40, Math.max(0, Math.round(x)))], { color: fr.t.accent, width: 2, n: 160 });
      ui.line(fr, () => pi[0], { color: fr.t.accent2, width: 1.4 });
      ui.legend(g, [
        { label: "p₁₁⁽ⁿ⁾ from state 1", color: fr.t.accent },
        { label: "stationary π₁", color: fr.t.accent2 },
      ]);
      const period = a === 1 && b === 1 ? 2 : 1;
      stat.set([
        ["P", "[[" + a.toFixed(2) + ", " + (1 - a).toFixed(2) + "], [" + (1 - b).toFixed(2) + ", " + b.toFixed(2) + "]]"],
        ["stationary π", pi.map((v) => v.toFixed(4)).join(", ")],
        ["second eigenvalue λ₂", lambda2.toFixed(4)],
        ["convergence rate |λ₂|", Math.abs(lambda2).toFixed(4)],
        ["aperiodic?", Math.abs(lambda2) < 1 ? "yes (|λ₂| < 1)" : "no (λ₂ = ±1)"],
        ["mean return time to state 1", (1 / pi[0]).toFixed(4)],
      ]);
    }

    ui.slider(row, "a = p₁₁", 0, 1, 0.02, a, (v) => { a = v; draw(); }, (v) => v.toFixed(2));
    ui.slider(row, "b = p₂₂", 0, 1, 0.02, b, (v) => { b = v; draw(); }, (v) => v.toFixed(2));
    draw();
  };

  /* ------------------------------------------------- Poisson process view */
  W.widgets["m5-poisson"] = function (body) {
    const row = ui.controls(body);
    let lambda = 2, T = 10, paths = 3;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 280);

    function draw() {
      const all = [];
      for (let p = 0; p < paths; p++) {
        const ev = [];
        let t = 0;
        for (;;) {
          t += num.expo(lambda);
          if (t > T) break;
          ev.push(t);
        }
        all.push(ev);
      }
      const fr = ui.frame(g, g, {
        xmin: 0, xmax: T, ymin: 0, ymax: paths + 0.6,
        xfmt: (v) => v.toFixed(1), yfmt: (v) => "", nx: 10, ny: 1, xlabel: "time",
      });
      const { ctx, t: th } = fr;
      all.forEach((ev, i) => {
        const y = fr.Y(i + 1);
        ctx.strokeStyle = th.grid;
        ctx.beginPath(); ctx.moveTo(fr.X(0), y); ctx.lineTo(fr.X(T), y); ctx.stroke();
        ctx.strokeStyle = th.accent; ctx.lineWidth = 1.6;
        ctx.beginPath();
        let prev = 0;
        ev.forEach((time, k) => {
          ctx.lineTo(fr.X(time), y);
          ctx.lineTo(fr.X(time), y - 12);
          ctx.lineTo(fr.X(time), y);
          prev = time;
        });
        ctx.stroke();
        ev.forEach((time) => {
          ctx.fillStyle = th.accent2;
          ctx.beginPath(); ctx.arc(fr.X(time), y - 12, 2.6, 0, 6.283); ctx.fill();
        });
      });
      const counts = all.map((e) => e.length);
      stat.set([
        ["rate λ", lambda.toFixed(2) + " per unit time"],
        ["horizon T", T.toFixed(1)],
        ["expected count λT", (lambda * T).toFixed(2)],
        ["simulated counts", counts.join(", ")],
        ["sample mean count", num.mean(counts).toFixed(2)],
        ["sd of counts (theory √(λT))", Math.sqrt(lambda * T).toFixed(2)],
      ]);
    }

    ui.slider(row, "rate λ", 0.2, 6, 0.1, lambda, (v) => { lambda = v; draw(); }, (v) => v.toFixed(1));
    ui.slider(row, "horizon T", 2, 40, 1, T, (v) => { T = v; draw(); });
    ui.slider(row, "independent paths", 1, 6, 1, paths, (v) => { paths = v; draw(); });
    ui.button(row, "Resimulate", draw);
    draw();
  };

  /* ------------------------------------------------ inter-arrival times */
  W.widgets["m5-interarrival"] = function (body) {
    const row = ui.controls(body);
    let lambda = 1.5, nObs = 2000;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 280);

    function draw() {
      const gaps = [];
      for (let i = 0; i < nObs; i++) gaps.push(num.expo(lambda));
      const lo = 0, hi = 5 / lambda, bins = 45;
      const counts = new Array(bins).fill(0);
      gaps.forEach((v) => {
        const i = Math.floor(((v - lo) / (hi - lo)) * bins);
        if (i >= 0 && i < bins) counts[i]++;
      });
      const w = (hi - lo) / bins;
      const dens = counts.map((c) => c / (nObs * w));
      const fr = ui.frame(g, g, {
        xmin: lo, xmax: hi, ymin: 0, ymax: Math.max(lambda * 1.1, Math.max(...dens) * 1.15),
        xfmt: (v) => v.toFixed(2), yfmt: (v) => v.toFixed(2), nx: 5, ny: 4, xlabel: "inter-arrival time",
      });
      ui.bars(fr, dens, { x0: lo, step: w, gap: 0.1, color: fr.t.fill, stroke: fr.t.accent });
      ui.line(fr, (x) => D.dexp(x, lambda), { color: fr.t.accent2, width: 2 });
      ui.legend(g, [
        { label: "simulated gaps", color: fr.t.accent },
        { label: "exponential density λe^{−λx}", color: fr.t.accent2 },
      ]);
      const m = num.mean(gaps), s = num.sd(gaps);
      const q = gaps.slice().sort((x, y) => x - y);
      stat.set([
        ["λ", lambda.toFixed(2)],
        ["sample mean gap", m.toFixed(4)],
        ["theoretical 1/λ", (1 / lambda).toFixed(4)],
        ["sample sd", s.toFixed(4)],
        ["theoretical 1/λ", (1 / lambda).toFixed(4)],
        ["sample median", num.quantile(q, 0.5).toFixed(4)],
        ["theoretical median ln2/λ", (Math.log(2) / lambda).toFixed(4)],
      ]);
    }
    ui.slider(row, "λ", 0.2, 5, 0.1, lambda, (v) => { lambda = v; draw(); }, (v) => v.toFixed(1));
    ui.slider(row, "observations", 200, 8000, 200, nObs, (v) => { nObs = v; draw(); });
    ui.button(row, "Resample", draw);
    draw();
  };

  /* -------------------------------------- non-homogeneous Poisson process */
  W.widgets["m5-nhpp"] = function (body) {
    const row = ui.controls(body);
    let amp = 6, base = 10, T = 24, showThin = "yes";
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 300);

    const lam = (t) => Math.max(0, base + amp * Math.sin((2 * Math.PI * t) / 24));
    const Lam = (t) => base * t + amp * (24 / (2 * Math.PI)) * (1 - Math.cos((2 * Math.PI * t) / 24));

    function draw() {
      const lamMax = base + Math.abs(amp);
      // thinning simulation
      const events = [];
      let t = 0;
      for (;;) {
        t += num.expo(lamMax);
        if (t > T) break;
        if (Math.random() <= lam(t) / lamMax) events.push(t);
      }
      const fr = ui.frame(g, g, {
        xmin: 0, xmax: T, ymin: 0, ymax: lamMax * 1.25,
        xfmt: (v) => v.toFixed(0), yfmt: (v) => v.toFixed(1), nx: 8, ny: 4, xlabel: "time (hours)",
      });
      ui.line(fr, lam, { color: fr.t.accent, width: 2 });
      ui.line(fr, () => lamMax, { color: fr.t.muted, width: 1 });
      ui.line(fr, (x) => (Lam(x) / Math.max(Lam(T), 1e-9)) * lamMax * 1.1, { color: fr.t.accent2, width: 1.6 });
      const { ctx } = fr;
      events.forEach((e) => {
        ctx.strokeStyle = fr.t.good;
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(fr.X(e), fr.Y(0));
        ctx.lineTo(fr.X(e), fr.Y(lam(e)));
        ctx.stroke();
        ctx.fillStyle = fr.t.good;
        ctx.beginPath(); ctx.arc(fr.X(e), fr.Y(lam(e)), 2.4, 0, 6.283); ctx.fill();
      });
      ui.legend(g, [
        { label: "intensity λ(t)", color: fr.t.accent },
        { label: "dominating λ̄", color: fr.t.muted },
        { label: "cumulative Λ(t), scaled", color: fr.t.accent2 },
        { label: "simulated arrivals", color: fr.t.good },
      ]);
      stat.set([
        ["expected count Λ(T)", Lam(T).toFixed(2)],
        ["simulated count", events.length],
        ["peak intensity", lamMax.toFixed(2)],
        ["Λ(6) − Λ(0) (first peak)", (Lam(6) - Lam(0)).toFixed(2)],
        ["method", showThin === "yes" ? "thinning with λ̄ = max λ" : "thinning"],
      ]);
    }

    ui.slider(row, "baseline rate", 2, 20, 0.5, base, (v) => { base = v; draw(); }, (v) => v.toFixed(1));
    ui.slider(row, "amplitude", 0, 10, 0.5, amp, (v) => { amp = v; draw(); }, (v) => v.toFixed(1));
    ui.slider(row, "horizon T (hours)", 6, 48, 1, T, (v) => { T = v; draw(); });
    ui.button(row, "Resimulate", draw);
    draw();
  };
})();
