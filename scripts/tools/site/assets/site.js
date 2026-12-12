
(function () {
  "use strict";
  const root = document.body.dataset.root;
  const side = document.getElementById("ui-side");
  const content = document.getElementById("ui-content");
  const results = document.getElementById("ui-results");
  const query = document.getElementById("ui-q");

  document.getElementById("ui-menu").addEventListener("click", () => side.classList.toggle("open"));
  document.addEventListener("keydown", (event) => {
    if (event.target.tagName === "INPUT" || event.ctrlKey || event.altKey || event.metaKey) return;
    const step = { ArrowLeft: "prev", ArrowRight: "next" }[event.key];
    const link = step && document.querySelector('a[rel="' + step + '"]');
    if (link) window.location.href = link.href;
  });
  const toc = document.querySelector("details.toc");
  if (toc && window.matchMedia("(max-width: 1400px)").matches) toc.removeAttribute("open");
  const current = side.querySelector("a.current");
  if (current) side.scrollTop = current.offsetTop - side.clientHeight / 2;
  const unfold = () => {
    const target = window.location.hash && document.getElementById(decodeURIComponent(window.location.hash.slice(1)));
    for (let node = target; node; node = node.parentElement) if (node.tagName === "DETAILS") node.open = true;
    if (target) target.scrollIntoView();
  };
  unfold();
  window.addEventListener("hashchange", unfold);

  const fold = (s) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  let index = null;
  let loading = false;

  function loadIndex(then) {
    if (index) return then();
    if (loading) return;
    loading = true;
    results.hidden = false;
    content.hidden = true;
    results.innerHTML = '<p class="meta">Loading the index…</p>';
    const tag = document.createElement("script");
    tag.src = root + "site/a/search_index.js";
    tag.onload = () => {
      index = window.SEARCH_INDEX;
      for (const s of index.s) { s.fh = fold(s.h); s.fx = fold(s.x); }
      then();
    };
    document.head.appendChild(tag);
  }

  function snippet(section, terms, position) {
    const start = Math.max(0, position - 70);
    const raw = section.x.slice(start, start + 240);
    const folded = section.fx.slice(start, start + 240);
    const marks = [];
    for (const t of terms) {
      let i = folded.indexOf(t);
      while (i >= 0) { marks.push([i, i + t.length]); i = folded.indexOf(t, i + t.length); }
    }
    marks.sort((a, b) => a[0] - b[0]);
    let out = start > 0 ? "… " : "";
    let at = 0;
    for (const [from, to] of marks) {
      if (from < at) continue;
      out += esc(raw.slice(at, from)) + "<mark>" + esc(raw.slice(from, to)) + "</mark>";
      at = to;
    }
    return out + esc(raw.slice(at)) + (start + 240 < section.x.length ? " …" : "");
  }

  function search() {
    const terms = fold(query.value).split(/\s+/).filter((t) => t.length > 1);
    if (!terms.length) { results.hidden = true; content.hidden = false; return; }
    const hits = [];
    for (const s of index.s) {
      let score = 0;
      let position = -1;
      let matched = true;
      for (const t of terms) {
        const inHeading = s.fh.includes(t);
        const i = s.fx.indexOf(t);
        if (!inHeading && i < 0) { matched = false; break; }
        score += (inHeading ? 10 : 0) + (i >= 0 ? 2 : 0) + Math.min(4, s.fx.split(t).length - 2);
        if (i >= 0 && position < 0) position = i;
      }
      if (matched) hits.push({ s, score, position });
    }
    hits.sort((a, b) => b.score - a.score);
    const shown = hits.slice(0, 100);
    const note = hits.length > shown.length ? " (showing the first " + shown.length + ")" : "";
    results.innerHTML = "<h1>Search: " + esc(query.value) + "</h1>" +
      '<p class="meta">Found ' + hits.length + " sections" + note + ". All words must be in the same section.</p>" +
      shown.map(({ s, position }) => {
        const page = index.p[s.p];
        return '<a class="hit" href="' + root + page.u + (s.a ? "#" + s.a : "") + '"><b>' + esc(s.h || page.t) +
          "</b><small>" + esc(page.t) + "</small><p>" + snippet(s, terms, Math.max(0, position)) + "</p></a>";
      }).join("");
    results.hidden = false;
    content.hidden = true;
    window.scrollTo(0, 0);
  }

  let timer = null;
  query.addEventListener("input", () => {
    clearTimeout(timer);
    timer = setTimeout(() => loadIndex(search), 180);
  });
  results.addEventListener("click", (event) => {
    if (!event.target.closest("a.hit")) return;
    query.value = "";
    results.hidden = true;
    content.hidden = false;
    side.classList.remove("open");
  });

  const scan = document.querySelector(".scan");
  if (scan) {
    const tip = scan.querySelector(".tip");
    let pinned = null;

    function unmark() {
      for (const marked of document.querySelectorAll(".locus.on, .word.on")) marked.classList.remove("on");
      tip.hidden = true;
    }

    function withWord(text, wanted) {
      let number = 0;
      return text.split(/(<[^>]*>|[.,\s]+)/).map((piece) => {
        if (!piece || /^(<[^>]*>|[.,\s]+)$/.test(piece)) return esc(piece);
        number += 1;
        return '<span class="word' + (number === wanted ? " on" : "") + '" data-word="' + number + '">' + esc(piece) + "</span>";
      }).join("");
    }

    function mark(name, word) {
      unmark();
      const line = document.getElementById(name);
      if (line) line.classList.add("on");
      const written = word && document.getElementById(name + "." + word);
      if (written) written.classList.add("on");
      const shape = scan.querySelector('.locus[data-locus="' + name + '"]');
      if (!shape) return null;
      shape.classList.add("on");
      tip.innerHTML = "<b>" + esc(name) + "</b>" + withWord(shape.dataset.text, word);
      tip.dataset.locus = name;
      tip.classList.toggle("pinned", pinned !== null);
      tip.hidden = false;
      const frame = scan.getBoundingClientRect();
      const at = shape.getBoundingClientRect();
      const under = at.bottom - frame.top + 6;
      const over = at.top - frame.top - tip.offsetHeight - 6;
      tip.style.top = (under + tip.offsetHeight <= frame.height || over < 0 ? under : over) + "px";
      tip.style.left = Math.max(0, Math.min(at.left - frame.left, frame.width - tip.offsetWidth)) + "px";
      return shape;
    }

    const named = (event) => {
      const hit = event.target.closest(".locus");
      return hit ? hit.dataset.locus : null;
    };
    for (const area of [scan, ...document.querySelectorAll(".loci")]) {
      area.addEventListener("mouseover", (event) => {
        const name = named(event);
        if (name && !pinned) mark(name);
      });
      area.addEventListener("mouseout", (event) => {
        if (named(event) && !pinned) unmark();
      });
      area.addEventListener("click", (event) => {
        const name = named(event);
        if (!name) return;
        event.stopPropagation();
        const written = event.target.closest(".word");
        const address = written ? written.id : name;
        pinned = pinned === address || (!written && pinned && pinned.startsWith(name + ".")) ? null : address;
        history.replaceState(null, "", pinned ? "#" + pinned : window.location.pathname + window.location.search);
        const shape = mark(name, written && pinned ? Number(written.id.slice(name.length + 1)) : 0);
        if (shape && area !== scan) shape.scrollIntoView({ block: "center", behavior: "smooth" });
      });
    }
    document.addEventListener("click", (event) => {
      if (event.target.closest(".located > input, .located > label")) return;
      pinned = null;
      unmark();
    });
    tip.addEventListener("click", (event) => {
      event.stopPropagation();
      const written = event.target.closest(".word");
      if (!written) return;
      pinned = tip.dataset.locus + "." + written.dataset.word;
      history.replaceState(null, "", "#" + pinned);
      mark(tip.dataset.locus, Number(written.dataset.word));
    });

    function markAddressed() {
      const address = decodeURIComponent(window.location.hash.slice(1));
      const word = /^(.+\.\d+)\.(\d+)$/.exec(address);
      const name = word && document.getElementById(word[1]) ? word[1] : address;
      if (!scan.querySelector('.locus[data-locus="' + name + '"]')) return;
      pinned = address;
      mark(name, name === address ? 0 : Number(word[2])).scrollIntoView({ block: "center" });
    }
    window.addEventListener("hashchange", markAddressed);
    window.addEventListener("load", markAddressed);
    markAddressed();

    const fullSize = document.getElementById("ui-full-size");
    fullSize.addEventListener("change", () => {
      const picture = scan.querySelector("img");
      if (fullSize.checked) picture.src = picture.dataset.full;
      if (pinned) markAddressed();
      else scan.parentElement.scrollIntoView({ block: "start" });
    });
  }

  const filter = document.getElementById("ui-filter");
  if (filter) {
    filter.addEventListener("input", () => {
      const wanted = filter.value.trim().toLowerCase();
      for (const group of document.querySelectorAll("details.dir")) {
        let visible = 0;
        for (const row of group.querySelectorAll("tbody tr")) {
          row.hidden = wanted !== "" && !row.dataset.name.includes(wanted);
          if (!row.hidden) visible += 1;
        }
        group.hidden = visible === 0;
        group.open = wanted !== "" && visible > 0;
      }
    });
  }
})();
