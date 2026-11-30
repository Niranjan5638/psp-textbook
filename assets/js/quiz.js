/* Quiz engine. Used by the module quizzes and by the timed practice examination.
   Questions are static HTML (so the page reads without JS); this file adds
   checking, hints, retry, scoring and local storage of results. */
(function () {
  "use strict";

  const KEY = "psp.quiz";

  function loadScores() {
    try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; }
  }
  function saveScore(id, rec) {
    const all = loadScores();
    all[id] = rec;
    try { localStorage.setItem(KEY, JSON.stringify(all)); } catch (e) {}
  }

  const num = (s) => {
    if (s == null) return NaN;
    const m = String(s).replace(/,/g, "").match(/-?\d*\.?\d+(?:[eE][-+]?\d+)?/);
    return m ? parseFloat(m[0]) : NaN;
  };

  function init(root, opts) {
    const items = Array.from(root.querySelectorAll(".q-item"));
    const bar = root.querySelector(".quiz-bar");
    const scoreEl = root.querySelector(".quiz-score");
    const summary = root.querySelector(".quiz-summary");
    const exam = opts.mode === "exam";
    const state = items.map(() => ({ answered: false, correct: false, attempts: 0 }));

    function updateScore() {
      const done = state.filter((s) => s.answered).length;
      const right = state.filter((s) => s.answered && s.correct).length;
      if (scoreEl) {
        scoreEl.textContent = right + " / " + items.length + " correct" +
          (done < items.length ? "  \u00b7  " + done + " attempted" : "");
      }
      return { done, right };
    }

    function reveal(qi, ok) {
      const el = items[qi];
      const fb = el.querySelector(".q-feedback");
      const verdict = fb.querySelector(".fb-verdict");
      const expl = fb.querySelector(".fb-expl");
      fb.classList.add("show");
      fb.classList.toggle("ok", ok);
      fb.classList.toggle("no", !ok);
      verdict.textContent = ok ? "Correct." : "Not correct.";
      if (expl) expl.hidden = false;
      el.querySelectorAll(".q-opt").forEach((lab) => {
        const v = Number(lab.dataset.value);
        if (v === Number(el.dataset.answer)) lab.classList.add("correct");
        else if (lab.querySelector("input")?.checked) lab.classList.add("wrong");
      });
      el.querySelectorAll("input, textarea").forEach((i) => (i.disabled = true));
      el.querySelector(".q-check")?.setAttribute("disabled", "disabled");
    }

    function check(qi) {
      const el = items[qi];
      const type = el.dataset.type;
      let ok = false;
      if (type === "mcq" || type === "tf") {
        const sel = el.querySelector("input:checked");
        if (!sel) { flash(el, "Choose an option first."); return; }
        ok = Number(sel.value) === Number(el.dataset.answer);
      } else if (type === "num") {
        const v = num(el.querySelector("input").value);
        const target = Number(el.dataset.answer);
        const tol = Number(el.dataset.tol || 0.01);
        if (isNaN(v)) { flash(el, "Enter a number first."); return; }
        ok = Math.abs(v - target) <= Math.max(tol, Math.abs(target) * tol);
      } else if (type === "concept") {
        const txt = el.querySelector("textarea").value.trim();
        if (txt.length < 15) { flash(el, "Write at least a sentence, then reveal the model answer."); return; }
        ok = true; // self-assessed; the model answer is shown for comparison
      }
      state[qi].answered = true;
      state[qi].attempts++;
      state[qi].correct = ok;
      reveal(qi, ok);
      updateScore();
      if (!exam && state.every((s) => s.answered)) finish();
    }

    function flash(el, msg) {
      let n = el.querySelector(".q-note");
      if (!n) {
        n = document.createElement("p");
        n.className = "q-note muted small";
        el.querySelector(".q-actions").appendChild(n);
      }
      n.textContent = msg;
      setTimeout(() => { n.textContent = ""; }, 2600);
    }

    function retry(qi) {
      const el = items[qi];
      state[qi] = { answered: false, correct: false, attempts: state[qi].attempts };
      el.querySelectorAll(".q-opt").forEach((l) => l.classList.remove("correct", "wrong"));
      el.querySelectorAll("input, textarea").forEach((i) => { i.disabled = false; i.checked = false; });
      const fb = el.querySelector(".q-feedback");
      fb.classList.remove("show", "ok", "no");
      el.querySelector(".q-check")?.removeAttribute("disabled");
      updateScore();
    }

    function finish() {
      if (!summary) return;
      const { right } = updateScore();
      const pct = Math.round((right / items.length) * 100);
      const key = root.dataset.quiz || "exam";
      saveScore(key, { right, total: items.length, pct, at: Date.now() });
      const band = pct >= 80 ? "Strong" : pct >= 60 ? "Satisfactory" : "Needs work";
      summary.hidden = false;
      summary.innerHTML =
        "<h3>Result: " + right + " / " + items.length + " (" + pct + "%) &mdash; " + band + "</h3>" +
        "<p>" + (pct >= 80
          ? "You can move on. Revisit any question you answered by elimination rather than derivation."
          : pct >= 60
          ? "The core is there. Rework the topics behind the questions you missed before continuing."
          : "Work through the module topics again, then retake this quiz. Focus on the definitions and the hypotheses of each theorem.") +
        "</p><p class='muted small'>Saved in this browser only.</p>";
      summary.scrollIntoView({ behavior: "smooth", block: "center" });
    }

    items.forEach((el, qi) => {
      const actions = el.querySelector(".q-actions");
      const checkBtn = document.createElement("button");
      checkBtn.className = "btn btn-small q-check";
      checkBtn.textContent = exam ? "Check" : "Check answer";
      checkBtn.addEventListener("click", () => check(qi));
      actions.appendChild(checkBtn);

      const hintBtn = el.querySelector(".q-hint-btn");
      hintBtn?.addEventListener("click", () => {
        const h = el.querySelector(".q-hint");
        h.hidden = !h.hidden;
        hintBtn.textContent = h.hidden ? "Show hint" : "Hide hint";
      });

      const retryBtn = el.querySelector(".q-retry");
      retryBtn?.addEventListener("click", () => retry(qi));

      if (el.dataset.type === "concept") {
        const selfOk = document.createElement("button");
        selfOk.className = "btn btn-small";
        selfOk.textContent = "I covered these points";
        selfOk.addEventListener("click", () => {
          const fb = el.querySelector(".q-feedback");
          fb.classList.add("show", "ok");
          fb.querySelector(".fb-verdict").textContent = "Marked as covered (self-assessed).";
          state[qi] = { answered: true, correct: true, attempts: 1 };
          updateScore();
        });
        actions.appendChild(selfOk);
      }
    });

    if (exam) {
      const submit = document.createElement("button");
      submit.className = "btn btn-primary";
      submit.textContent = "Submit paper";
      submit.addEventListener("click", finish);
      bar.appendChild(submit);
    }

    updateScore();
  }

  document.addEventListener("DOMContentLoaded", () => {
    const quizRoot = document.getElementById("quizRoot");
    if (quizRoot) init(quizRoot, { mode: "quiz" });

    const examRoot = document.getElementById("examRoot");
    if (examRoot) {
      init(examRoot, { mode: "exam" });
      const timer = document.getElementById("examTimer");
      let left = Number(examRoot.dataset.minutes || 90) * 60;
      const tick = () => {
        const m = Math.floor(left / 60), s = left % 60;
        if (timer) timer.textContent = String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0");
        if (left <= 0) {
          clearInterval(id);
          if (timer) timer.textContent = "Time up";
          document.querySelector("#examRoot .btn-primary")?.click();
          return;
        }
        left--;
      };
      const id = setInterval(tick, 1000);
      tick();
    }
  });
})();
