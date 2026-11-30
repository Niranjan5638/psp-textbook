/* Module 1 figures: sampling, counting, Bayes' theorem, independence. */
(function () {
  "use strict";
  const W = window.PSP, ui = W.ui, n = W.num;

  /* ---------------------------------------------- dice and coin sampler */
  W.widgets["m1-dice"] = function (body) {
    const row = ui.controls(body);
    let rolls = 600, faces = 6;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 280);
    let counts = new Array(faces).fill(0), total = 0;

    function draw() {
      const fr = ui.frame(g, g, {
        xmin: 0.5, xmax: faces + 0.5, ymin: 0, ymax: 0.42,
        xfmt: (v) => (Number.isInteger(v) ? String(v) : ""),
        yfmt: (v) => v.toFixed(2), nx: faces, ny: 4,
        xlabel: "face",
      });
      const freq = counts.map((c) => (total ? c / total : 0));
      ui.bars(fr, freq, { x0: 0.5, step: 1, gap: 0.28, color: fr.t.fill, stroke: fr.t.accent });
      ui.line(fr, () => 1 / faces, { color: fr.t.accent2, width: 2 });
      ui.legend(g, [
        { label: "observed relative frequency", color: fr.t.accent },
        { label: "theoretical 1/" + faces, color: fr.t.accent2 },
      ]);
      const m = n.mean(counts.map((c, i) => (c / Math.max(total, 1)) * (i + 1)));
      const maxDev = Math.max(...freq.map((f) => Math.abs(f - 1 / faces)));
      stat.set([
        ["rolls", total],
        ["empirical mean", m.toFixed(4)],
        ["theoretical mean", ((faces + 1) / 2).toFixed(4)],
        ["max |freq − 1/" + faces + "|", maxDev.toFixed(4)],
        ["bound 1/√rolls", (1 / Math.sqrt(Math.max(total, 1))).toFixed(4)],
      ]);
    }

    function roll(k) {
      for (let i = 0; i < k; i++) {
        counts[Math.floor(Math.random() * faces)]++;
        total++;
      }
      draw();
    }

    ui.slider(row, "rolls per batch", 1, 2000, 1, rolls, (v) => (rolls = v), (v) => v + " rolls");
    ui.slider(row, "faces", 2, 12, 1, faces, (v) => {
      faces = v; counts = new Array(faces).fill(0); total = 0; draw();
    }, (v) => v + " faces");
    ui.button(row, "Roll", () => roll(rolls));
    ui.button(row, "Reset", () => { counts = new Array(faces).fill(0); total = 0; draw(); });
    draw();
  };

  /* --------------------------------------------------- counting schemes */
  W.widgets["m1-combinatorics"] = function (body) {
    const row = ui.controls(body);
    let nn = 8, r = 3, order = "yes", repl = "no";
    const out = ui.h("div", { class: "w-stat" });
    body.appendChild(out);
    const note = ui.h("p", { class: "muted small", style: "margin:.6rem 0 0" });
    body.appendChild(note);

    function count() {
      const f = W.math.fact;
      let value, formula, why;
      if (order === "yes" && repl === "yes") {
        value = Math.pow(nn, r); formula = "n^r";
        why = "each of the r positions independently takes any of the n objects";
      } else if (order === "yes" && repl === "no") {
        value = r <= nn ? f(nn) / f(nn - r) : 0; formula = "(n)_r = n(n−1)…(n−r+1)";
        why = "ordered draws without replacement: the pool shrinks each time";
      } else if (order === "no" && repl === "no") {
        value = r <= nn ? W.math.binom(nn, r) : 0; formula = "C(n,r)";
        why = "unordered draws without replacement: divide the ordered count by r!";
      } else {
        value = W.math.binom(nn + r - 1, r); formula = "C(n+r−1,r)";
        why = "stars and bars: distributions of r identical items into n boxes";
      }
      const total = Math.pow(nn, r);
      out.innerHTML =
        "<span>count: <b>" + (Number.isFinite(value) ? Math.round(value).toLocaleString() : "—") + "</b></span>" +
        "<span>formula: <b>" + formula + "</b></span>" +
        "<span>as a fraction of all n<sup>r</sup> ordered draws: <b>" +
        (total && value ? (value / total).toFixed(5) : "—") + "</b></span>";
      note.textContent = why + ". With n = " + nn + " and r = " + r + ", n^r = " + total.toLocaleString() + ".";
    }

    ui.slider(row, "n (objects)", 1, 20, 1, nn, (v) => { nn = v; count(); });
    ui.slider(row, "r (draws)", 0, 12, 1, r, (v) => { r = v; count(); });
    ui.select(row, "order matters?", [["yes", "yes"], ["no", "no"]], order, (v) => { order = v; count(); });
    ui.select(row, "replacement?", [["no", "without"], ["yes", "with"]], repl, (v) => { repl = v; count(); });
    count();
  };

  /* ------------------------------------------------------ Bayes explorer */
  W.widgets["m1-bayes"] = function (body) {
    const row = ui.controls(body);
    let prev = 0.01, sens = 0.99, spec = 0.95;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 240);

    function draw() {
      const pPos = sens * prev + (1 - spec) * (1 - prev);
      const post = pPos > 0 ? (sens * prev) / pPos : 0;
      const fr = ui.frame(g, g, {
        xmin: 0, xmax: 1, ymin: 0, ymax: 1, nx: 5, ny: 4,
        xfmt: (v) => v.toFixed(1), yfmt: (v) => v.toFixed(1),
        xlabel: "probability",
      });
      const { ctx, plot, t } = fr;
      // posterior bar and prior bar
      const drawBar = (yTop, p, color, label) => {
        const y0 = fr.Y(yTop), hgt = 22;
        ctx.fillStyle = t.grid;
        ctx.fillRect(plot.x, y0, plot.w, hgt);
        ctx.fillStyle = color;
        ctx.fillRect(plot.x, y0, plot.w * p, hgt);
        ctx.fillStyle = t.fg;
        ctx.font = "11px ui-sans-serif, system-ui, sans-serif";
        ctx.textAlign = "left";
        ctx.fillText(label + " " + p.toFixed(4), plot.x + 4, y0 - 5);
      };
      drawBar(0.86, prev, t.accent2, "prior P(disease)");
      drawBar(0.56, post, t.accent, "posterior P(disease | positive test)");
      // likelihood ratio bar
      ctx.fillStyle = t.muted;
      ctx.textAlign = "left";
      ctx.fillText("likelihood ratio  P(+|D)/P(+|not D) = " +
        ((spec < 1 ? sens / (1 - spec) : Infinity)).toFixed(2), plot.x, fr.Y(0.18));
      ctx.fillText("posterior odds = prior odds × likelihood ratio = " +
        (post > 0 && post < 1 ? (post / (1 - post)).toFixed(2) + " : 1" : "—"), plot.x, fr.Y(0.10));

      stat.set([
        ["P(positive test)", pPos.toFixed(4)],
        ["P(disease | positive)", (post * 100).toFixed(2) + "%"],
        ["P(disease | negative)", (((1 - sens) * prev) / Math.max(1e-12, 1 - pPos) * 100).toFixed(3) + "%"],
        ["false positives per true positive", (post > 0 ? (1 - post) / post : Infinity).toFixed(2)],
      ]);
    }

    ui.slider(row, "prevalence", 0.001, 0.5, 0.001, prev, (v) => { prev = v; draw(); }, (v) => (100 * v).toFixed(1) + "%");
    ui.slider(row, "sensitivity P(+|D)", 0.5, 1, 0.005, sens, (v) => { sens = v; draw(); }, (v) => (100 * v).toFixed(1) + "%");
    ui.slider(row, "specificity P(−|not D)", 0.5, 1, 0.005, spec, (v) => { spec = v; draw(); }, (v) => (100 * v).toFixed(1) + "%");
    draw();
  };

  /* -------------------------------------------------- independence tester */
  W.widgets["m1-independence"] = function (body) {
    const row = ui.controls(body);
    let p11 = 0.2, p12 = 0.3, p21 = 0.25;
    const stat = ui.statBox(body);
    const g = ui.canvas(body, 220);

    function draw() {
      const p22 = 1 - p11 - p12 - p21;
      const pX1 = p11 + p12, pX0 = 1 - pX1;
      const pY1 = p11 + p21, pY0 = 1 - pY1;
      const indep = Math.abs(p11 - pX1 * pY1);
      const fr = ui.frame(g, g, {
        xmin: 0, xmax: 2, ymin: 0, ymax: 2, nx: 2, ny: 2,
        xfmt: () => "", yfmt: () => "",
        xlabel: "Y = 1            Y = 0",
      });
      const { ctx, plot, t } = fr;
      const cells = [[p11, 0, 0], [p12, 1, 0], [p21, 0, 1], [p22, 1, 1]];
      cells.forEach(([p, i, j]) => {
        const x = plot.x + i * plot.w / 2, y = plot.y + j * plot.h / 2;
        const a = Math.max(0, Math.min(1, p));
        ctx.fillStyle = "rgba(51,53,110," + (0.08 + 0.85 * a) + ")";
        ctx.fillRect(x + 2, y + 2, plot.w / 2 - 4, plot.h / 2 - 4);
        ctx.fillStyle = a > 0.45 ? "#fff" : t.fg;
        ctx.font = "13px ui-sans-serif, system-ui, sans-serif";
        ctx.textAlign = "center";
        ctx.fillText("X=" + (1 - i) + ",Y=" + (1 - j) + "  " + p.toFixed(3), x + plot.w / 4, y + plot.h / 4 + 5);
      });

      stat.set([
        ["P(X=1)", pX1.toFixed(3)],
        ["P(Y=1)", pY1.toFixed(3)],
        ["P(X=1)P(Y=1)", (pX1 * pY1).toFixed(3)],
        ["P(X=1,Y=1)", p11.toFixed(3)],
        ["max |joint − product|", indep.toFixed(3)],
        ["verdict", indep < 0.001 ? "independent" : "dependent"],
      ]);
    }

    ui.slider(row, "P(X=1,Y=1)", 0, 1, 0.005, p11, (v) => { p11 = v; draw(); }, (v) => v.toFixed(3));
    ui.slider(row, "P(X=1,Y=0)", 0, 1, 0.005, p12, (v) => { p12 = v; draw(); }, (v) => v.toFixed(3));
    ui.slider(row, "P(X=0,Y=1)", 0, 1, 0.005, p21, (v) => { p21 = v; draw(); }, (v) => v.toFixed(3));
    draw();
  };
})();
