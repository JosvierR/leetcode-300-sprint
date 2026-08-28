const KEYWORDS = new Set([
  "False", "None", "True", "and", "as", "assert", "async", "await", "break",
  "class", "continue", "def", "del", "elif", "else", "except", "finally", "for",
  "from", "global", "if", "import", "in", "is", "lambda", "nonlocal", "not",
  "or", "pass", "raise", "return", "try", "while", "with", "yield",
]);

const state = {
  problems: [],
  filtered: [],
  selected: 1,
  source: "mine",
  payload: null,
  difficulty: "all",
  category: "all",
  query: "",
};

const els = {
  search: document.getElementById("search"),
  category: document.getElementById("category"),
  list: document.getElementById("problem-list"),
  listCount: document.getElementById("list-count"),
  loadedCount: document.getElementById("loaded-count"),
  progressFill: document.getElementById("progress-fill"),
  title: document.getElementById("problem-title"),
  diff: document.getElementById("problem-diff"),
  pattern: document.getElementById("problem-pattern"),
  lc: document.getElementById("problem-lc"),
  link: document.getElementById("leetcode-link"),
  status: document.getElementById("status-pill"),
  readme: document.getElementById("readme"),
  code: document.getElementById("code"),
  prompt: document.getElementById("term-prompt"),
  term: document.getElementById("term"),
  copy: document.getElementById("copy-btn"),
  divider: document.getElementById("divider"),
  split: document.getElementById("split"),
  left: document.querySelector(".pane-left"),
  toast: document.getElementById("toast"),
};

function pad(n) {
  return String(n).padStart(3, "0");
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

function toast(message) {
  els.toast.hidden = false;
  els.toast.textContent = message;
  els.toast.classList.add("show");
  clearTimeout(toast._t);
  toast._t = setTimeout(() => els.toast.classList.remove("show"), 1600);
}

function highlightPython(source) {
  const src = source.replace(/\r\n/g, "\n");
  const n = src.length;
  let i = 0;
  let html = "";

  const push = (cls, text) => {
    html += `<span class="${cls}">${escapeHtml(text)}</span>`;
  };

  while (i < n) {
    const ch = src[i];

    if (ch === "#") {
      let j = i;
      while (j < n && src[j] !== "\n") j += 1;
      push("tok-cmt", src.slice(i, j));
      i = j;
      continue;
    }

    if (src.startsWith('"""', i) || src.startsWith("'''", i)) {
      const q = src.slice(i, i + 3);
      let j = i + 3;
      const found = src.indexOf(q, j);
      j = found === -1 ? n : found + 3;
      push("tok-str", src.slice(i, j));
      i = j;
      continue;
    }

    if (ch === '"' || ch === "'") {
      const q = ch;
      let j = i + 1;
      while (j < n) {
        if (src[j] === "\\") {
          j += 2;
          continue;
        }
        if (src[j] === q) {
          j += 1;
          break;
        }
        if (src[j] === "\n") break;
        j += 1;
      }
      push("tok-str", src.slice(i, j));
      i = j;
      continue;
    }

    if (/[0-9]/.test(ch)) {
      let j = i + 1;
      while (j < n && /[0-9xXa-fA-F_.]/.test(src[j])) j += 1;
      push("tok-num", src.slice(i, j));
      i = j;
      continue;
    }

    if (ch === "@") {
      let j = i + 1;
      while (j < n && /[A-Za-z0-9_]/.test(src[j])) j += 1;
      push("tok-dec", src.slice(i, j));
      i = j;
      continue;
    }

    if (/[A-Za-z_]/.test(ch)) {
      let j = i + 1;
      while (j < n && /[A-Za-z0-9_]/.test(src[j])) j += 1;
      const word = src.slice(i, j);
      if (KEYWORDS.has(word)) {
        push("tok-kw", word);
        let k = j;
        while (k < n && /[ \t]/.test(src[k])) k += 1;
        if ((word === "def" || word === "class") && /[A-Za-z_]/.test(src[k] || "")) {
          html += escapeHtml(src.slice(j, k));
          let m = k + 1;
          while (m < n && /[A-Za-z0-9_]/.test(src[m])) m += 1;
          push(word === "class" ? "tok-cls" : "tok-fn", src.slice(k, m));
          i = m;
          continue;
        }
        i = j;
        continue;
      }
      html += escapeHtml(word);
      i = j;
      continue;
    }

    html += escapeHtml(ch);
    i += 1;
  }

  return html.split("\n").map((line, index) => {
    return `<div class="tline"><span class="ln">${index + 1}</span><span class="lc">${
      line || " "
    }</span></div>`;
  }).join("");
}

function matchesProblem(problem) {
  if (state.difficulty !== "all" && problem.difficulty !== state.difficulty) return false;
  if (state.category !== "all" && problem.categorySlug !== state.category) return false;
  const q = state.query.trim().toLowerCase();
  if (!q) return true;
  return [
    pad(problem.sprintNumber),
    String(problem.sprintNumber),
    String(problem.leetcodeNumber),
    problem.title,
    problem.slug,
    problem.category,
  ]
    .join(" ")
    .toLowerCase()
    .includes(q);
}

function currentCode() {
  if (!state.payload) return "";
  return state.source === "mine" ? state.payload.mine : state.payload.reference;
}

function renderCode() {
  const code = currentCode();
  els.code.innerHTML = highlightPython(code);
  const file = state.source === "mine" ? "my_solution.py" : "reference_solution.py";
  els.prompt.textContent = `answerscode ~/solutions — cat ${file}`;
}

function renderList() {
  state.filtered = state.problems.filter(matchesProblem);
  els.listCount.textContent = `${state.filtered.length} problem${state.filtered.length === 1 ? "" : "s"}`;
  const filled = state.problems.filter((p) => p.hasMine).length;
  els.loadedCount.textContent = `${filled} / 300 answers`;
  els.progressFill.style.width = `${(filled / Math.max(state.problems.length, 1)) * 100}%`;

  const fragments = [];
  let last = null;
  state.filtered.forEach((problem, index) => {
    if (problem.category !== last) {
      last = problem.category;
      fragments.push(`<div class="group-label">${escapeHtml(problem.category)}</div>`);
    }
    const active = problem.sprintNumber === state.selected ? " active" : "";
    fragments.push(`
      <button class="item${active}" data-sprint="${problem.sprintNumber}" style="animation-delay:${Math.min(index, 24) * 18}ms">
        <span class="num">${pad(problem.sprintNumber)}</span>
        <span class="name">${escapeHtml(problem.title)}</span>
        <span class="diff ${escapeHtml(problem.difficulty)}">${escapeHtml(problem.difficulty)}</span>
      </button>
    `);
  });
  els.list.innerHTML = fragments.join("") || `<div class="empty">No matches.</div>`;
}

function renderHead(problem) {
  els.title.textContent = `${pad(problem.sprintNumber)}. ${problem.title}`;
  els.diff.textContent = problem.difficulty;
  els.diff.className = `diff ${problem.difficulty}`;
  els.pattern.textContent = problem.category;
  els.lc.textContent = `LC ${problem.leetcodeNumber}`;
  els.link.href = problem.leetcodeUrl;
  const status = problem.personalStatus || "TODO";
  els.status.textContent = status;
  els.status.className = `status-pill ${status}`;
  document.title = `${problem.title} — answerscode`;
}

function replay(node) {
  node.classList.remove("enter");
  void node.offsetWidth;
  node.classList.add("enter");
}

function setSource(source) {
  state.source = source;
  document.querySelectorAll(".tab").forEach((tab) => {
    tab.classList.toggle("active", tab.dataset.source === source);
  });
  renderCode();
}

async function selectProblem(sprint, pushHash = true) {
  state.selected = sprint;
  if (pushHash) history.replaceState(null, "", `#${sprint}`);
  renderList();
  const active = els.list.querySelector(".item.active");
  if (active) active.scrollIntoView({ block: "nearest" });
  els.readme.innerHTML = `<p class="empty">Loading…</p>`;
  try {
    const res = await fetch(`/api/problems/${sprint}`);
    if (!res.ok) throw new Error("Could not load problem");
    state.payload = await res.json();
    renderHead(state.payload.problem);
    els.readme.innerHTML = state.payload.readmeHtml;
    setSource(state.source);
    replay(els.readme);
    replay(els.term);
  } catch (error) {
    els.readme.innerHTML = `<p class="error">${escapeHtml(error.message)}</p>`;
  }
}

function bind() {
  document.querySelectorAll(".chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      document.querySelectorAll(".chip").forEach((c) => c.classList.remove("active"));
      chip.classList.add("active");
      state.difficulty = chip.dataset.difficulty;
      renderList();
    });
  });
  els.category.addEventListener("change", () => {
    state.category = els.category.value;
    renderList();
  });
  els.search.addEventListener("input", () => {
    state.query = els.search.value;
    renderList();
  });
  els.list.addEventListener("click", (event) => {
    const button = event.target.closest(".item");
    if (button) selectProblem(Number(button.dataset.sprint));
  });
  document.querySelectorAll(".tab").forEach((tab) => {
    tab.addEventListener("click", () => setSource(tab.dataset.source));
  });
  els.copy.addEventListener("click", async () => {
    await navigator.clipboard.writeText(currentCode());
    toast("Copied");
  });

  let dragging = false;
  els.divider.addEventListener("mousedown", () => {
    dragging = true;
    els.divider.classList.add("dragging");
  });
  window.addEventListener("mouseup", () => {
    dragging = false;
    els.divider.classList.remove("dragging");
  });
  window.addEventListener("mousemove", (event) => {
    if (!dragging) return;
    const rect = els.split.getBoundingClientRect();
    const pct = Math.min(70, Math.max(30, ((event.clientX - rect.left) / rect.width) * 100));
    els.left.style.width = `${pct}%`;
  });

  window.addEventListener("keydown", (event) => {
    if (event.key === "/" && document.activeElement !== els.search) {
      event.preventDefault();
      els.search.focus();
      return;
    }
    if (["INPUT", "SELECT", "TEXTAREA"].includes(document.activeElement.tagName)) return;
    const index = state.filtered.findIndex((p) => p.sprintNumber === state.selected);
    if (event.key === "ArrowDown" || event.key === "j") {
      const next = state.filtered[index + 1];
      if (next) selectProblem(next.sprintNumber);
    }
    if (event.key === "ArrowUp" || event.key === "k") {
      const prev = state.filtered[index - 1];
      if (prev) selectProblem(prev.sprintNumber);
    }
  });
}

async function init() {
  bind();
  const res = await fetch("/api/problems");
  const data = await res.json();
  state.problems = data.problems;
  for (const category of data.categories) {
    const option = document.createElement("option");
    option.value = category.slug;
    option.textContent = `${category.name} (${category.count})`;
    els.category.appendChild(option);
  }
  renderList();
  const hash = Number(location.hash.replace("#", ""));
  const start = Number.isInteger(hash) && hash >= 1 && hash <= 300 ? hash : 1;
  window.addEventListener("hashchange", () => {
    const n = Number(location.hash.replace("#", ""));
    if (Number.isInteger(n)) selectProblem(n, false);
  });
  await selectProblem(start, false);
}

init().catch((error) => {
  els.readme.innerHTML = `<p class="error">${escapeHtml(error.message)}</p>`;
});
