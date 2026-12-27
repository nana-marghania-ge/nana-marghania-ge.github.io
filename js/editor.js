// ფანქარი: ტექსტების რედაქტირება. ცვლილება ინახება js/content.js ფაილში GitHub-ის საშუალებით.
(function () {
  "use strict";
  var el = window.SITE.el, API = "https://api.github.com/repos/nana-marghania-ge/nana-marghania-ge.github.io/contents/js/content.js";
  var NEW_KEY = "https://github.com/settings/personal-access-tokens/new";
  var MUST = "h1,h2,h3,legend,h1 span,a span,a b,dt"; // ეს ტექსტები ცარიელი ვერ იქნება
  var original = {}, editing = false;
  function getKey() { try { return localStorage.getItem("editorKey"); } catch (e) { return null; } }

  function api(method, body) {
    return fetch(API + (method === "GET" ? "?ref=main&t=" + Date.now() : ""), {
      method: method, cache: "no-store", body: body && JSON.stringify(body),
      headers: { Authorization: "Bearer " + getKey(), Accept: "application/vnd.github+json" }
    }).catch(function () { throw new Error("კავშირი ვერ დამყარდა. შეამოწმეთ ინტერნეტი."); }).then(function (r) {
      if (r.ok) return r.json();
      if (r.status === 401) { forget(); throw new Error("გასაღები არასწორია ან ვადა გაუვიდა. ჩაწერეთ ახალი."); }
      if (r.status === 409) throw new Error("საიტი ამ დროს სხვაგანაც შეიცვალა. კიდევ ერთხელ დააჭირეთ შენახვას.");
      if (r.status === 403 || r.status === 404) throw new Error("გასაღებს შენახვის უფლება არ აქვს. შექმნისას Contents უნდა იყოს Read and write.");
      throw new Error("GitHub-მა შეცდომა დააბრუნა (" + r.status + "). სცადეთ მოგვიანებით.");
    });
  }
  function load() {
    return api("GET").then(function (f) {
      var bytes = Uint8Array.from(atob(f.content.replace(/\s/g, "")), function (c) { return c.charCodeAt(0); });
      var text = new TextDecoder().decode(bytes);
      return { sha: f.sha, content: JSON.parse(text.slice(text.indexOf("{"), text.lastIndexOf("}") + 1)) };
    });
  }
  function encode(content) {
    var s = ""; new TextEncoder().encode("window.CONTENT = " + JSON.stringify(content, null, 2) + ";\n")
      .forEach(function (b) { s += String.fromCharCode(b); });
    return btoa(s);
  }

  // ღილაკები
  var msg = el("p", { role: "status" });
  var pencil = el("button", { type: "button", class: "btn", text: "✎ შეცვლა" });
  var save = el("button", { type: "button", class: "btn", text: "შენახვა" });
  var cancel = el("button", { type: "button", class: "quiet", text: "გაუქმება" });
  var out = el("button", { type: "button", class: "quiet", text: "გასაღების წაშლა" });
  document.body.appendChild(el("div", { class: "editbar" }, [msg, save, cancel, pencil, out]));

  // გასაღების ფანჯარა
  var input = el("input", { type: "password", id: "ekey", autocomplete: "off", spellcheck: "false" });
  var err = el("p", { class: "err", role: "alert" });
  var close = el("button", { type: "button", class: "quiet", text: "დახურვა" });
  var keyForm = el("form", {}, [
    el("h2", { text: "რედაქტორის გასაღები" }),
    el("p", { text: "ჩასვით GitHub-ის გასაღები. ის მხოლოდ ამ ბრაუზერში შეინახება, ამიტომ საერთო კომპიუტერზე ნუ ჩაწერთ." }),
    el("label", { for: "ekey", text: "გასაღები" }), input, err,
    el("div", { class: "row" }, [el("button", { type: "submit", class: "btn", text: "შესვლა" }), close]),
    el("p", {}, [el("a", { href: NEW_KEY, target: "_blank", rel: "noopener", text: "ახალი გასაღების შექმნა GitHub-ზე" })])]);
  var dialog = el("dialog", { class: "keybox" }, [keyForm]);
  document.body.appendChild(dialog);
  function askKey(text) { err.textContent = text || ""; input.value = ""; if (!dialog.open) dialog.showModal(); }
  close.addEventListener("click", function () { dialog.close(); });
  keyForm.addEventListener("submit", function (e) {
    e.preventDefault();
    var k = input.value.trim();
    if (k.indexOf("github_pat_") !== 0) { err.textContent = "გასაღები უნდა იწყებოდეს ასე: github_pat_"; return; }
    try { localStorage.setItem("editorKey", k); } catch (x) { err.textContent = "ბრაუზერმა გასაღები ვერ შეინახა."; return; }
    dialog.close(); start();
  });
  function forget() { try { localStorage.removeItem("editorKey"); } catch (e) {} view(); }

  function view() {
    save.hidden = cancel.hidden = !editing; pencil.hidden = editing; out.hidden = editing || !getKey();
    document.body.classList.toggle("editing", editing);
  }
  function busy(on) { [save, cancel, pencil, out].forEach(function (b) { b.disabled = on; }); }
  function fields() { return Array.prototype.slice.call(document.querySelectorAll("[data-edit]")); }
  function clean(n) { return n.textContent.replace(/\s+/g, " ").trim(); }

  function start() {
    if (!getKey()) { askKey(); return; }
    busy(true); msg.textContent = "იტვირთება…";
    load().then(function (r) {
      window.SITE.apply(r.content); editing = true; original = {};
      var res = document.getElementById("result"); if (res) res.hidden = true;
      fields().forEach(function (n) {
        original[n.dataset.edit] = clean(n);
        n.contentEditable = "true"; n.setAttribute("role", "textbox");
      });
      document.querySelectorAll("[data-link]").forEach(function (n) {
        original[n.dataset.link] = n.dataset.url;
        var box = el("input", { type: "url", placeholder: "https://", "aria-label": "სამუშაო სივრცის ბმული" });
        box.value = n.dataset.url; n.querySelector(".door").replaceChildren(box);
      });
      msg.textContent = "დააჭირეთ მონიშნულ ტექსტს და შეცვალეთ.";
    }).catch(function (e) { msg.textContent = e.message; if (!getKey()) askKey(e.message); })
      .then(function () { busy(false); view(); });
  }
  function changes() {
    var c = {};
    fields().forEach(function (n) { var t = clean(n); if (t !== original[n.dataset.edit]) c[n.dataset.edit] = t; });
    document.querySelectorAll("[data-link]").forEach(function (n) {
      var t = n.querySelector("input").value.trim(); if (t !== original[n.dataset.link]) c[n.dataset.link] = t;
    });
    return c;
  }
  function stop(content) {
    fields().forEach(function (n) { n.removeAttribute("contenteditable"); n.removeAttribute("role"); });
    editing = false; window.SITE.apply(content); view();
  }
  pencil.addEventListener("click", start);
  out.addEventListener("click", function () { if (window.confirm("წავშალოთ გასაღები ამ ბრაუზერიდან?")) { forget(); msg.textContent = "გასაღები წაიშალა."; } });
  cancel.addEventListener("click", function () {
    if (Object.keys(changes()).length && !window.confirm("შეუნახავი ცვლილებები დაიკარგება. გავაუქმოთ?")) return;
    stop(original); msg.textContent = "";
  });
  save.addEventListener("click", function () {
    var c = changes(), n = Object.keys(c).length;
    if (!n) { stop(original); msg.textContent = "არაფერი შეცვლილა."; return; }
    var empty = fields().filter(function (f) { return f.matches(MUST) && !clean(f); })[0];
    if (empty) { msg.textContent = "სათაური და დებულება ცარიელი ვერ იქნება."; empty.focus(); return; }
    var bad = Array.prototype.filter.call(document.querySelectorAll("[data-link] input"), function (i) {
      return i.value.trim() && !/^https:\/\/\S+$/.test(i.value.trim());
    })[0];
    if (bad) { msg.textContent = "ბმული უნდა იწყებოდეს ასე: https://"; bad.focus(); return; }
    busy(true); msg.textContent = "ინახება…";
    load().then(function (r) {
      var next = Object.assign({}, r.content, c), me = {
        name: "Nana Marghania", email: "374360479+nana-marghania-ge@users.noreply.github.com" };
      return api("PUT", { message: "Edit website text", content: encode(next), sha: r.sha, branch: "main", author: me, committer: me });
    }).then(function () {
      stop(Object.assign({}, original, c)); msg.textContent = "შენახულია. საიტზე 10 წუთამდე გამოჩნდება.";
    }).catch(function (e) { msg.textContent = e.message; if (!getKey()) askKey(e.message); })
      .then(function () { busy(false); });
  });
  document.addEventListener("keydown", function (e) { if (editing && e.key === "Enter" && e.target.isContentEditable) e.preventDefault(); });
  document.addEventListener("paste", function (e) {
    if (!editing || !e.target.closest || !e.target.closest("[data-edit]")) return;
    e.preventDefault();
    document.execCommand("insertText", false, e.clipboardData.getData("text/plain").replace(/\s+/g, " "));
  });
  window.addEventListener("beforeunload", function (e) { if (editing && Object.keys(changes()).length) e.preventDefault(); });
  document.addEventListener("click", function (e) { if (editing && e.target.closest("[data-edit]") && e.target.closest("a")) e.preventDefault(); }, true);
  view(); if (!getKey()) askKey();
})();
