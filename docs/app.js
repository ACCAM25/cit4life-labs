(function () {
  "use strict";

  var data = window.CATALOG;
  if (!data) {
    document.getElementById("groups").textContent = "Não foi possível carregar o catálogo.";
    return;
  }

  var topicsById = {};
  data.topics.forEach(function (t) { topicsById[t.id] = t; });

  var state = { topic: "todos", query: "" };

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text != null) node.textContent = text;
    return node;
  }

  function initials(title) {
    var words = title.replace(/[^\p{L}\p{N} ]/gu, " ").split(/\s+/).filter(Boolean);
    if (words.length === 1) return words[0].slice(0, 2).toUpperCase();
    return (words[0][0] + words[1][0]).toUpperCase();
  }

  function normalize(text) {
    return text.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
  }

  function marketplaceCmd() { return "/plugin marketplace add " + data.repo; }
  function installCmd(topic) { return "/plugin install " + topic.plugin + "@cit4life-labs"; }
  function downloadUrl(tool) { return "downloads/" + tool.skill + ".zip"; }

  function card(tool, featured) {
    var topic = topicsById[tool.topic];
    var c = el("article", "card");

    var top = el("div", "card-top");
    top.appendChild(el("span", "badge", initials(tool.title)));
    if (featured) top.appendChild(el("span", "tag-featured", "Destaque"));
    c.appendChild(top);

    c.appendChild(el("span", "topic", topic.label));
    c.appendChild(el("h3", null, tool.title));
    c.appendChild(el("p", null, tool.summary));

    var forLine = el("p", "for");
    forLine.appendChild(el("b", null, "Para: "));
    forLine.appendChild(document.createTextNode(tool.for));
    c.appendChild(forLine);

    var actions = el("div", "card-actions");
    var dl = el("a", "btn btn-primary btn-small", "Baixar");
    dl.href = downloadUrl(tool);
    dl.setAttribute("download", "");
    dl.setAttribute("aria-label", "Baixar " + tool.title);
    actions.appendChild(dl);

    var how = el("button", "btn btn-ghost btn-small", "Como usar");
    how.type = "button";
    how.setAttribute("aria-label", "Como usar " + tool.title);
    how.addEventListener("click", function () { openModal(tool); });
    actions.appendChild(how);
    c.appendChild(actions);
    return c;
  }

  function renderFeatured() {
    var box = document.getElementById("featured");
    data.tools.filter(function (t) { return t.featured; }).forEach(function (t) {
      box.appendChild(card(t, true));
    });
  }

  function renderChips() {
    var box = document.getElementById("chips");
    var all = [{ id: "todos", label: "Todos" }].concat(data.topics);
    all.forEach(function (t) {
      var b = el("button", "chip", t.label);
      b.type = "button";
      b.dataset.topic = t.id;
      b.setAttribute("aria-pressed", String(t.id === state.topic));
      b.addEventListener("click", function () {
        state.topic = t.id;
        box.querySelectorAll(".chip").forEach(function (x) {
          x.setAttribute("aria-pressed", String(x.dataset.topic === state.topic));
        });
        renderGroups();
      });
      box.appendChild(b);
    });
  }

  function matches(tool) {
    if (state.topic !== "todos" && tool.topic !== state.topic) return false;
    if (!state.query) return true;
    var hay = normalize([tool.title, tool.summary, tool.for, tool.keywords || "", topicsById[tool.topic].label].join(" "));
    return normalize(state.query).split(/\s+/).every(function (w) { return hay.indexOf(w) !== -1; });
  }

  function renderGroups() {
    var box = document.getElementById("groups");
    box.textContent = "";
    var total = 0;
    data.topics.forEach(function (topic) {
      var tools = data.tools.filter(function (t) { return t.topic === topic.id && matches(t); });
      if (!tools.length) return;
      total += tools.length;
      var group = el("section", "group");
      group.setAttribute("aria-label", topic.label);
      var head = el("div", "group-head");
      head.appendChild(el("h3", null, topic.label));
      head.appendChild(el("code", null, installCmd(topic)));
      group.appendChild(head);
      var grid = el("div", "grid");
      tools.forEach(function (t) { grid.appendChild(card(t, false)); });
      group.appendChild(grid);
      box.appendChild(group);
    });
    document.getElementById("empty").hidden = total !== 0;
    document.getElementById("count").textContent =
      total === data.tools.length ? data.tools.length + " ferramentas" : total + " de " + data.tools.length + " ferramentas";
  }

  var modal = document.getElementById("modal");
  function openModal(tool) {
    var topic = topicsById[tool.topic];
    document.getElementById("modal-topic").textContent = topic.label;
    document.getElementById("modal-title").textContent = tool.title;
    document.getElementById("modal-summary").textContent = tool.summary;
    document.getElementById("modal-for").textContent = tool.for;
    document.getElementById("modal-try").textContent = tool.try;
    document.getElementById("modal-cmd").textContent = installCmd(topic);
    var dl = document.getElementById("modal-download");
    dl.href = downloadUrl(tool);
    if (typeof modal.showModal === "function") modal.showModal();
    else modal.setAttribute("open", "");
  }
  modal.addEventListener("click", function (e) { if (e.target === modal) modal.close(); });
  document.getElementById("modal-help").addEventListener("click", function () { modal.close(); });

  document.addEventListener("click", function (e) {
    var btn = e.target.closest(".copy");
    if (!btn) return;
    var text = document.getElementById(btn.dataset.copy).textContent;
    var done = function () {
      var old = btn.textContent;
      btn.textContent = "Copiado";
      setTimeout(function () { btn.textContent = old; }, 1500);
    };
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () {});
  });

  document.getElementById("search").addEventListener("input", function (e) {
    state.query = e.target.value.trim();
    renderGroups();
  });

  document.querySelectorAll(".js-contact").forEach(function (a) { a.href = data.contact_url; });
  document.getElementById("cmd-marketplace").textContent = marketplaceCmd();
  document.getElementById("cmd-install").textContent = installCmd(data.topics[0]);
  document.getElementById("stat-tools").textContent = data.tools.length;
  document.getElementById("stat-topics").textContent = data.topics.length;

  renderFeatured();
  renderChips();
  renderGroups();
})();
