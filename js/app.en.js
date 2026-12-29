// იქმნება ავტომატურად js/app.js-იდან (_src/build.py). ხელით არ შეცვალოთ.
(function () {
  "use strict";
  var EN = document.documentElement.lang === "en"; // ფანქრის ტექსტები მხოლოდ ქართულ ვერსიას ეხება
  var LEVELS = ["Not yet in place", "We have started", "We do this often", "It is established practice"];
  var AREAS = [
    { name: "Leadership and shared vision", items: [
      "We reflect self-assessment results in the school development plan.",
      "We base our decisions on data and evidence.",
      "In questionnaires and focus groups we get honest answers, not “pleasing” ones."],
      tools: ["focus-group","questionnaire","swot"],
      ask: ["Which recent decision did we make without evidence, and what was the result?", "What would help people answer our questions honestly?"] },
    { name: "Teaching and learning", items: [
      "Teachers observe and discuss each other's lessons.",
      "Analysis of student results shapes how we plan teaching.",
      "Students also assess their own learning."],
      tools: ["student-feedback","summative"],
      ask: ["What have we changed in our teaching based on the latest student results?", "What stops teachers from observing each other's lessons?"] },
    { name: "Reflection and feedback", items: [
      "We regularly set aside time for team reflection.",
      "Feedback is specific and points to the next step.",
      "We talk openly about difficulties and do not look for someone to blame."],
      tools: ["critical-friend","wall"],
      ask: ["What has changed in practice since the last feedback?", "What do we need to make it safe to talk about difficulties?"] },
    { name: "Planning and monitoring", items: [
      "Every activity has a person responsible and a deadline.",
      "We check the results of activities against indicators agreed in advance.",
      "We share successful experience with colleagues and other schools."],
      tools: ["intervention-plan","practice-card"],
      ask: ["Which planned activity was not carried out, and why?", "What evidence will convince us that an activity has worked?"] }
  ];
  var store = {
    get: function (k) { try { return JSON.parse(localStorage.getItem(k)) || {}; } catch (e) { return {}; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} },
    del: function (k) { try { localStorage.removeItem(k); } catch (e) {} }
  };
  function el(tag, props, kids) {
    var n = document.createElement(tag);
    Object.keys(props || {}).forEach(function (k) {
      if (k === "text") n.textContent = props[k]; else n.setAttribute(k, props[k]);
    });
    (kids || []).forEach(function (c) { n.appendChild(c); });
    return n;
  }

  var TOOLS = {
    "focus-group": "Focus Group Questions", "questionnaire": "A Questionnaire That Shows Reality", "practice-card": "Good Practice Card", "swot": "SWOT Analysis", "intervention-plan": "Intervention Planning Tool",
    "student-feedback": "Student Feedback Form", "summative": "Self- and Peer Assessment in Summative Tasks",
    "critical-friend": "Critical Friend", "teacher-tips": "Practical Research Tips for Teachers and School Leaders", "wall": "Challenge Wall", "council-of-europe": "Council of Europe Examples"
  };
  function toolName(id) { return (!EN && (window.CONTENT || {})[id + ".name"]) || TOOLS[id]; }
  function byId(id) { return document.getElementById(id); }
  function saveFile(name, text, type, plain) {
    use("save-" + name, "Saved: " + name);
    var url = URL.createObjectURL(new Blob([(plain ? "" : "\ufeff") + text], { type: type + ";charset=utf-8" }));
    var a = el("a", { href: url, download: name });
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }

  // მენიუ
  var menu = document.querySelector(".menu"), nav = document.getElementById("nav");
  function setMenu(open) { menu.setAttribute("aria-expanded", open); nav.classList.toggle("open", open); }
  menu.addEventListener("click", function () { setMenu(menu.getAttribute("aria-expanded") !== "true"); });
  nav.addEventListener("click", function (e) { if (e.target.tagName === "A") setMenu(false); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });

  // ზარისა და თვალის ჩამოსაშლელი ფანჯარა
  function popup(btn, panel, opened) {
    function show(open) {
      panel.hidden = !open; btn.setAttribute("aria-expanded", open);
      if (open) { setMenu(false); if (opened) opened(); }
    }
    btn.addEventListener("click", function () { show(panel.hidden); });
    menu.addEventListener("click", function () { show(false); });
    document.addEventListener("click", function (e) { if (!panel.hidden && !btn.parentNode.contains(e.target)) show(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) { show(false); btn.focus(); } });
    return show;
  }
  popup(byId("eye"), byId("stats"));

  // ზარი: ახალი მასალა. ნანახი ახსოვს მხოლოდ ამ ბრაუზერს
  (function () {
    var bell = byId("bell"), panel = byId("news"), count = byId("bellCount"), seen = store.get("news").ids || [];
    var ids = Array.prototype.map.call(panel.querySelectorAll("li"), function (li) { return li.dataset.id; });
    var fresh = ids.filter(function (i) { return seen.indexOf(i) < 0; }).length;
    count.textContent = fresh; count.hidden = !fresh;
    if (fresh) bell.setAttribute("aria-label", bell.getAttribute("aria-label") + ": " + fresh);
    var show = popup(bell, panel, function () { store.set("news", { ids: ids }); count.hidden = true; });
    if (location.hash === "#news") show(true);
  })();

  // თვითშეფასება
  if (byId("assessForm")) (function () {
  var form = document.getElementById("assessForm"), result = document.getElementById("result");
  var answers = store.get("assess2"), total = AREAS.length * 3;
  // ვინ ავსებს: სკოლა, ჯგუფი და თარიღი
  var info = store.get("assessInfo"), d0 = new Date();
  var today = d0.getFullYear() + "-" + ("0" + (d0.getMonth() + 1)).slice(-2) + "-" + ("0" + d0.getDate()).slice(-2);
  function pick(id, first, list) {
    return el("select", { id: id }, [el("option", { value: "", text: first })].concat(list.map(function (o) { return el("option", { value: o[0], text: o[1] }); })));
  }
  var aSchool = pick("aSchool", "Choose a school", [["obcha", "Giorgi Getsadze Public School of the Village of Pirveli Obcha"], ["dimi1", "Dimi Village Public School No. 1"], ["dimi", "Dimi Village Public School"], ["other", "Another school"]]);
  var aOther = el("input", { id: "aOther", maxlength: "120" });
  var aWho = pick("aWho", "Choose", [["group", "Working group"], ["lead", "School leadership"], ["teachers", "Teachers"]]);
  var aDate = el("input", { id: "aDate", type: "date" });
  var otherBox = el("div", { class: "wide" }, [el("label", { for: "aOther", text: "School name" }), aOther]);
  form.appendChild(el("div", { class: "whobox" }, [
    el("div", { class: "wide" }, [el("label", { for: "aSchool", text: "Which school is completing this?" }), aSchool]), otherBox,
    el("div", {}, [el("label", { for: "aWho", text: "Who is completing it?" }), aWho]),
    el("div", {}, [el("label", { for: "aDate", text: "Date completed" }), aDate])]));
  function fillInfo() {
    aSchool.value = info.school || ""; aOther.value = info.other || ""; aWho.value = info.who || ""; aDate.value = info.date || today;
    otherBox.hidden = aSchool.value !== "other";
  }
  fillInfo();
  function chosen(s) { return s.value ? s.options[s.selectedIndex].textContent : ""; }
  function schoolName() { return aSchool.value === "other" ? aOther.value.trim() : chosen(aSchool); }
  function niceDate() { return (aDate.value || today).split("-").reverse().join("."); }
  function saveInfo() {
    info = { school: aSchool.value, other: aOther.value, who: aWho.value, date: aDate.value }; store.set("assessInfo", info);
    otherBox.hidden = aSchool.value !== "other"; result.hidden = true;
    if (schoolName()) { aSchool.classList.remove("missing"); aOther.classList.remove("missing"); }
  }
  form.querySelector(".whobox").addEventListener("input", saveInfo);
  AREAS.forEach(function (area, a) {
    var box = el("div", { class: "area" }, [el("h3", { text: area.name, "data-edit": "area" + a })]);
    area.items.forEach(function (text, i) {
      var id = "q" + a + "_" + i;
      var opts = el("div", { class: "scale" }, LEVELS.map(function (lab, l) {
        var input = el("input", { type: "radio", name: id, value: l + 1 });
        if (answers[id] === l + 1) input.checked = true;
        return el("label", {}, [input, el("span", { text: lab })]);
      }));
      box.appendChild(el("fieldset", { id: id }, [el("legend", { text: text, "data-edit": id }), opts]));
    });
    // განსახილველი კითხვები: ჩანს მხოლოდ რედაქტირებისას და შედეგში
    box.appendChild(el("ul", { class: "asks", id: "asks" + a }, area.ask.map(function (q, i) {
      return el("li", { text: q, "data-edit": "ask" + a + "_" + i });
    })));
    form.appendChild(box);
  });
  var status = el("p", { class: "status", role: "status" });
  form.appendChild(el("div", { class: "row" }, [
    el("button", { class: "btn", type: "submit", text: "See the result" }), status]));
  function progress() { status.textContent = "Completed " + Object.keys(answers).length + " / " + total; }
  progress();
  form.addEventListener("change", function (e) {
    if (e.target.type !== "radio") return;
    answers[e.target.name] = Number(e.target.value);
    document.getElementById(e.target.name).classList.remove("missing");
    store.set("assess2", answers); progress(); result.hidden = true;
  });
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!schoolName()) {
      var need = aSchool.value === "other" ? aOther : aSchool;
      need.classList.add("missing"); status.textContent = "First choose which school is completing this."; need.focus(); return;
    }
    var missing = Array.prototype.filter.call(form.querySelectorAll("fieldset"), function (f) {
      f.classList.toggle("missing", !answers[f.id]); return !answers[f.id];
    });
    if (missing.length) {
      status.textContent = "Unanswered: " + missing.length + " of 12. They are highlighted.";
      missing[0].querySelector("input").focus(); return;
    }
    progress(); showResult();
  });
  function showResult() {
    var scores = AREAS.map(function (area, a) {
      return {
        tools: area.tools, name: document.querySelector("[data-edit=area" + a + "]").textContent,
        ask: Array.prototype.map.call(document.querySelectorAll("#asks" + a + " li"), function (li) { return li.textContent; }).filter(Boolean),
        sum: answers["q" + a + "_0"] + answers["q" + a + "_1"] + answers["q" + a + "_2"]
      };
    });
    var min = Math.min.apply(null, scores.map(function (s) { return s.sum; }));
    var low = scores.filter(function (s) { return s.sum === min; });
    result.textContent = "";
    result.appendChild(el("h3", { text: "School result" }));
    result.appendChild(el("p", { class: "whois" }, [el("b", { text: schoolName() }), el("span", { text: (aWho.value ? chosen(aWho) + ", " : "") + niceDate() })]));
    scores.forEach(function (s) {
      var fill = el("i"); fill.style.width = (s.sum / 12 * 100) + "%";
      result.appendChild(el("div", { class: "meter" + (s.sum === min && min < 12 ? " low" : "") }, [
        el("span", { text: s.name }), el("b", { text: s.sum + " / 12" }),
        el("div", { class: "track", "aria-hidden": "true" }, [fill])]));
    });
    if (min === 12) {
      result.appendChild(el("p", { text: "You gave every area the highest rating. Discuss in your team what evidence supports this." }));
    } else {
      result.appendChild(el("h4", { text: "Where to start the discussion" }));
      low.forEach(function (s) {
        result.appendChild(el("p", { class: "lowname", text: s.name }));
        result.appendChild(el("ul", {}, s.ask.map(function (q) { return el("li", { text: q }); })));
        result.appendChild(el("p", { class: "uses" }, [el("span", { text: "Tools that can help:" })].concat(s.tools.map(function (id) {
          return el("a", { class: "more", href: "/en/tools/" + id + ".html", text: toolName(id) });
        }))));
      });
    }
    var print = el("button", { class: "btn", type: "button", text: "Print or save as PDF" });
    print.addEventListener("click", function () { window.print(); });
    var reset = el("button", { class: "quiet", type: "button", text: "Start again" });
    reset.addEventListener("click", function () {
      answers = {}; info = {}; store.del("assess2"); store.del("assessInfo"); form.reset(); fillInfo(); progress(); result.hidden = true;
      document.getElementById("assess").scrollIntoView();
    });
    // წერილი იხსნება სკოლის ელფოსტაში. საიტი თვითონ არაფერს აგზავნის
    var phone = window.matchMedia("(pointer: coarse)").matches, to = byId("write").dataset.to;
    var letter = ["School: " + schoolName(), "Completed by: " + (chosen(aWho) || "-"), "Date: " + niceDate(), ""].concat(scores.map(function (s, a) {
      return s.name + ": " + s.sum + " / 12 (" + [0, 1, 2].map(function (i) { return answers["q" + a + "_" + i]; }).join(", ") + ")";
    }), ["", "1 = " + LEVELS[0] + ", 4 = " + LEVELS[3]]).join("\n");
    var su = encodeURIComponent("Self-assessment result: " + schoolName()), body = encodeURIComponent(letter);
    var gm = el("a", { class: "btn", id: "aGmail", target: "_blank", rel: "noopener", text: "Send the result to the mentor", href: "https://mail.google.com/mail/?view=cm&fs=1&to=" + to + "&su=" + su + "&body=" + body });
    var ml = el("a", { class: phone ? "btn" : "more", id: "aMail", text: phone ? "Send the result to the mentor" : "Use another email app", href: "mailto:" + to + "?subject=" + su + "&body=" + body.replace(/%0A/g, "%0D%0A") });
    [gm, ml].forEach(function (x) { x.addEventListener("click", function () { count("contact", "Contact us", true); }); });
    result.appendChild(el("div", { class: "row send" }, phone ? [ml] : [gm, ml]));
    result.appendChild(el("p", { class: "hint noprint", text: "Your email opens with the message ready. Press send there." }));
    print.className = "quiet";
    result.appendChild(el("div", { class: "row" }, [print, reset]));
    use("assess-result", "Self-assessment result");
    result.hidden = false; result.focus({ preventScroll: true }); result.scrollIntoView({ block: "start" });
  }
  })();

  // რეფლექსია
  if (byId("reflectForm")) (function () {
  var rf = document.getElementById("reflectForm"), rs = document.getElementById("reflectStatus");
  var areas = Array.prototype.slice.call(rf.querySelectorAll("textarea")), notes = store.get("reflect");
  areas.forEach(function (t) { t.value = notes[t.id] || ""; });
  rf.addEventListener("input", function (e) { notes[e.target.id] = e.target.value; store.set("reflect", notes); rs.textContent = ""; });
  rf.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!areas.some(function (t) { return t.value.trim(); })) { rs.textContent = "Answer at least one question first."; areas[0].focus(); return; }
    var text = "Reflection sheet\r\n\r\n" + areas.map(function (t) {
      return rf.querySelector("label[for=" + t.id + "]").textContent + "\r\n" + (t.value.trim() || "-");
    }).join("\r\n\r\n");
    saveFile("refleqsia.txt", text, "text/plain");
    rs.textContent = "The file has been downloaded.";
  });
  document.getElementById("clearReflect").addEventListener("click", function () {
    if (!areas.some(function (t) { return t.value; }) || !window.confirm("Delete your notes?")) return;
    notes = {}; store.del("reflect"); rf.reset(); rs.textContent = "Your notes have been deleted.";
  });
  })();

  // ძიება და ფილტრი (ინსტრუმენტები, ლიტერატურა)
  if (byId("find")) (function () {
    var chips = document.querySelectorAll(".chips button"), rows = document.querySelectorAll("#findlist > li"), kind = "";
    function update() {
      var q = byId("find").value.trim().toLowerCase(), n = 0;
      rows.forEach(function (li) {
        var ok = (!kind || li.dataset.k.split(" ").indexOf(kind) > -1) && li.textContent.toLowerCase().indexOf(q) > -1;
        li.hidden = !ok; if (ok) n++;
      });
      byId("found").textContent = n === rows.length ? "" : n ? "Found: " + n : "Nothing found. Try another word.";
    }
    byId("find").addEventListener("input", update);
    chips.forEach(function (b) {
      b.addEventListener("click", function () {
        kind = b.dataset.f; chips.forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); update();
      });
    });
  })();

  // გაზიარება და ბეჭდვა
  document.querySelectorAll("[data-print]").forEach(function (b) { b.addEventListener("click", function () { window.print(); }); });
  document.querySelectorAll("[data-share]").forEach(function (b) {
    b.addEventListener("click", function () {
      var url = location.origin + location.pathname;
      if (navigator.share) { navigator.share({ title: document.title, url: url }).catch(function () {}); return; }
      Promise.resolve(navigator.clipboard && navigator.clipboard.writeText(url)).then(function () {
        byId("shareStatus").textContent = navigator.clipboard ? "Link copied." : url;
      }).catch(function () { byId("shareStatus").textContent = url; });
    });
  });

  // სკოლის მიერ გამოყენებული ინსტრუმენტები: მონიშვნა ბრაუზერში ინახება და წერილით იგზავნება
  if (byId("usedForm")) (function () {
    var form = byId("usedForm"), school = byId("uSchool"), used = store.get("used"), boxes = Array.prototype.slice.call(form.querySelectorAll("input"));
    var small = window.matchMedia("(pointer: coarse)").matches;
    function label(x) { return x.parentNode.textContent.trim(); }
    function cards() {
      document.querySelectorAll("[data-mine]").forEach(function (n) {
        var ids = used[n.dataset.mine] || [], list = boxes.filter(function (x) { return ids.indexOf(x.value) > -1; });
        n.textContent = ""; n.hidden = !list.length;
        if (!list.length) return;
        n.appendChild(el("p", { class: "tag", text: "Your selection" }));
        n.appendChild(el("ul", { class: "usedlist" }, list.map(function (x) { return el("li", { text: label(x) }); })));
        n.appendChild(el("p", { class: "by", text: "Visible only in this browser for now. The mentor will publish it for everyone." }));
      });
    }
    function draw() {
      var on = boxes.filter(function (x) { return x.checked; });
      byId("uTools").disabled = !school.value; byId("uSend").hidden = !on.length;
      byId("uStatus").textContent = !school.value ? "Choose a school first." : on.length ? "Your email will open with the message ready. Press send there." : "Tick at least one tool.";
      if (on.length) {
        var su = encodeURIComponent("Tools used by the school"), body = encodeURIComponent(school.options[school.selectedIndex].text + "\n\n" + on.map(function (x) { return "- " + label(x); }).join("\n"));
        byId("uGmail").href = "https://mail.google.com/mail/?view=cm&fs=1&to=" + form.dataset.to + "&su=" + su + "&body=" + body;
        byId("uMail").href = "mailto:" + form.dataset.to + "?subject=" + su + "&body=" + body.replace(/%0A/g, "%0D%0A");
      }
    }
    if (small) { byId("uGmail").hidden = true; byId("uMail").className = "btn"; byId("uMail").textContent = "Send to the mentor"; }
    school.value = "";
    school.addEventListener("change", function () {
      var ids = used[school.value] || [];
      boxes.forEach(function (x) { x.checked = ids.indexOf(x.value) > -1; }); draw();
    });
    byId("uTools").addEventListener("change", function () {
      used[school.value] = boxes.filter(function (x) { return x.checked; }).map(function (x) { return x.value; });
      store.set("used", used); draw(); cards();
    });
    form.addEventListener("submit", function (ev) { ev.preventDefault(); });
    boxes.forEach(function (x) { x.checked = false; }); draw(); cards();
  })();

  // აქტივობების დამგეგმავი
  if (byId("planForm")) (function () {
    var STAT = { planned: "Planned", progress: "In progress", done: "Done" }, school = byId("pSchool"), saved = store.get("plan");
    var items = Array.isArray(saved.items) ? saved.items : [];
    function names(id) { var n = document.querySelector('[data-edit="' + id + '.name"]'); return n ? n.textContent : ""; }
    function draw() {
      store.set("plan", { items: items });
      var list = byId("planList"); list.textContent = "";
      items.sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : 0; });
      var done = items.filter(function (x) { return x.status === "done"; }).length;
      byId("planCount").textContent = items.length ? "Completed " + done + " / " + items.length : "No activities yet. Add the first one.";
      byId("planCsv").hidden = !items.length;
      items.forEach(function (x) {
        var sel = el("select", { "aria-label": "Status: " + x.title }, Object.keys(STAT).map(function (k) { return el("option", { value: k, text: STAT[k] }); }));
        sel.value = x.status;
        sel.addEventListener("change", function () { x.status = sel.value; draw(); });
        var del = el("button", { type: "button", class: "quiet", text: "Delete", "aria-label": "Delete: " + x.title });
        del.addEventListener("click", function () { if (window.confirm("Delete “" + x.title + "”?")) { items.splice(items.indexOf(x), 1); draw(); } });
        list.appendChild(el("li", { class: x.status }, [
          el("p", { class: "tag", text: x.date.split("-").reverse().join(".") }), el("h3", { text: x.title }),
          el("p", { class: "by", text: names(x.school) })].concat(x.note ? [el("p", { text: x.note })] : [], [el("div", { class: "row" }, [sel, del])])));
      });
    }
    var want = new URLSearchParams(location.search).get("plan");
    if (want && TOOLS[want]) byId("pTitle").value = toolName(want);
    byId("planForm").addEventListener("submit", function (e) {
      e.preventDefault();
      var title = byId("pTitle").value.trim(), date = byId("pDate").value;
      if (!title || !date) { byId("planMsg").textContent = "Enter an activity and a date."; byId(title ? "pDate" : "pTitle").focus(); return; }
      items.push({ title: title, date: date, school: school.value, status: byId("pStatus").value, note: byId("pNote").value.trim() });
      byId("pTitle").value = byId("pNote").value = ""; byId("planMsg").textContent = "Activity added."; draw();
    });
    byId("planCsv").addEventListener("click", function () {
      var rows = [["School", "Activity", "Date", "Status", "Description"]].concat(items.map(function (x) { return [names(x.school), x.title, x.date, STAT[x.status], x.note]; }));
      saveFile("aqtivobebi.csv", rows.map(function (r) {
        return r.map(function (v) { v = String(v || ""); if (/^[=+\-@]/.test(v)) v = "'" + v; return '"' + v.replace(/"/g, '""') + '"'; }).join(",");
      }).join("\r\n"), "text/csv");
    });
    draw();
  })();

  // კალენდარი: ღონისძიებები გვერდზევე წერია (_src/events.json)
  if (byId("cal")) (function () {
    var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
    var DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], now = new Date(), cur = new Date(now.getFullYear(), now.getMonth(), 1);
    function two(n) { return (n < 10 ? "0" : "") + n; }
    function key(d) { return d.getFullYear() + "-" + two(d.getMonth() + 1) + "-" + two(d.getDate()); }
    var today = key(now), items = Array.prototype.slice.call(document.querySelectorAll("#events li")), past = 0;
    function part(li, s) { return li.querySelector(s).textContent; }
    function ics(li) {
      var d = li.dataset.date.split("-").map(Number), t = li.dataset.time, start, end;
      function utc(x) { return x.toISOString().replace(/[-:]|\.\d+/g, ""); }
      if (t) { // თბილისის დრო: UTC+4
        var from = Date.UTC(d[0], d[1] - 1, d[2], Number(t.slice(0, 2)) - 4, Number(t.slice(3)));
        start = "DTSTART:" + utc(new Date(from)); end = "DTEND:" + utc(new Date(from + 36e5));
      } else {
        start = "DTSTART;VALUE=DATE:" + li.dataset.date.replace(/-/g, "");
        end = "DTEND;VALUE=DATE:" + utc(new Date(Date.UTC(d[0], d[1] - 1, d[2] + 1))).slice(0, 8);
      }
      function safe(s) { return s.replace(/([\\;,])/g, "\\$1"); }
      saveFile("event-" + li.dataset.date + ".ics", ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//nana-marghania-ge//calendar//KA", "BEGIN:VEVENT",
        "UID:" + li.dataset.date + "-" + items.indexOf(li) + "@nana-marghania-ge.github.io", "DTSTAMP:" + utc(new Date()), start, end,
        "SUMMARY:" + safe(part(li, "h3")), "LOCATION:" + safe(part(li, ".place")), "DESCRIPTION:" + safe(part(li, ".what")), "END:VEVENT", "END:VCALENDAR", ""].join("\r\n"), "text/calendar", true);
    }
    items.forEach(function (li) {
      if (li.dataset.date < today) { byId("past").appendChild(li); past++; return; }
      var add = el("button", { type: "button", class: "quiet", text: "Add to calendar" });
      add.addEventListener("click", function () { ics(li); }); li.appendChild(add);
    });
    byId("pastBox").hidden = !past; byId("noEvents").hidden = past < items.length;
    function draw() {
      var grid = byId("calGrid"), y = cur.getFullYear(), m = cur.getMonth(), n = new Date(y, m + 1, 0).getDate(), i;
      byId("calTitle").textContent = MONTHS[m] + " " + y; grid.textContent = "";
      DAYS.forEach(function (d) { grid.appendChild(el("span", { class: "dow", text: d })); });
      for (i = (cur.getDay() + 6) % 7; i > 0; i--) grid.appendChild(el("span"));
      for (i = 1; i <= n; i++) (function (day) {
        var k = key(new Date(y, m, day)), on = items.filter(function (li) { return li.dataset.date === k; });
        var cell = el(on.length ? "button" : "span", { class: "day" + (k === today ? " today" : "") + (on.length ? " " + on[0].className : ""), text: String(day) });
        if (k === today) cell.setAttribute("aria-current", "date");
        if (on.length) {
          cell.type = "button"; cell.setAttribute("aria-label", day + " " + MONTHS[m] + ": " + on.map(function (li) { return part(li, "h3"); }).join("; "));
          cell.addEventListener("click", function () { if (k < today) byId("pastBox").open = true; on[0].focus({ preventScroll: true }); on[0].scrollIntoView({ block: "nearest" }); });
        }
        grid.appendChild(cell);
      })(i);
    }
    byId("calPrev").addEventListener("click", function () { cur.setMonth(cur.getMonth() - 1); draw(); });
    byId("calNext").addEventListener("click", function () { cur.setMonth(cur.getMonth() + 1); draw(); });
    byId("cal").hidden = false; draw();
  })();

  // ფანქრით შეცვლილი ტექსტები (js/content.js) ანაცვლებს საწყისს
  function apply(content) {
    document.querySelectorAll("[data-edit]").forEach(function (n) {
      if (!EN && typeof content[n.dataset.edit] === "string") n.textContent = content[n.dataset.edit];
    });
    document.querySelectorAll("[data-link]").forEach(function (n) {
      if (typeof content[n.dataset.link] === "string") n.dataset.url = content[n.dataset.link];
      var door = n.querySelector(".door"); door.textContent = "";
      if (/^https:\/\//.test(n.dataset.url)) door.appendChild(el("a", { class: "btn", href: n.dataset.url, target: "_blank", rel: "noopener", text: "School workspace" }));
    });
  }
  apply(window.CONTENT || {});
  window.SITE = { apply: apply, el: el };

  // ნახვების სტატისტიკა: nana-marghania.goatcounter.com. cookie-ები და გარე სკრიპტი არ გამოიყენება.
  // მფლობელის ბრაუზერი (ფანქრის გასაღებით), ავტომატური ტესტები და ლოკალური ვერსია არ ითვლება.
  var STATS = "https://nana-marghania.goatcounter.com";
  // ns=true: ყოველი გახსნა ითვლება, ერთი ადამიანის განმეორებითიც
  function count(path, title, event) {
    var own = null; try { own = localStorage.getItem("editorKey"); } catch (e) {}
    if (own || navigator.webdriver || location.hostname !== "nana-marghania-ge.github.io" || !navigator.sendBeacon) return;
    var from = !event && document.referrer.indexOf(location.origin) !== 0 ? document.referrer : "";
    navigator.sendBeacon(STATS + "/count?p=" + encodeURIComponent(path) + "&t=" + encodeURIComponent(title) + "&ns=true" + (event ? "&e=true" : "") +
      (from ? "&r=" + encodeURIComponent(from) : "") + "&s=" + screen.width + "&rnd=" + Math.random().toString(36).slice(2, 7));
  }
  // ყოველი გამოყენება ორჯერ იგზავნება: თავისი სახელით და საერთო მთვლელში "usage"
  function use(path, title) { count(path, title, true); count("usage", "All uses", true); }
  function view() { count(location.pathname.replace(/index\.html$/, ""), document.title); }
  view(); window.addEventListener("pageshow", function (e) { if (e.persisted) view(); });
  function clicked(e) {
    var a = e.target.closest && e.target.closest('a[href^="/docs/"]'); if (!a || (e.type === "auxclick" && e.button !== 1)) return;
    var file = a.getAttribute("href").slice(6); use("file-" + file, "File: " + file);
  }
  // მოწერის ღილაკი
  (function () {
    var box = byId("write"), text = byId("wText"), phone = window.matchMedia("(pointer: coarse)").matches;
    popup(byId("writeBtn"), byId("writeBox"), function () { text.focus(); });
    if (phone) { byId("wGmail").hidden = true; byId("wMail").className = "btn"; byId("wMail").textContent = "Send"; }
    function send(id, make) {
      byId(id).addEventListener("click", function (e) {
        var name = byId("wName").value.trim(), t = text.value.trim();
        if (!t) { e.preventDefault(); byId("wStatus").textContent = "Please write a message first."; text.focus(); return; }
        byId("wStatus").textContent = "";
        this.href = make(box.dataset.to, encodeURIComponent("Message from the website" + (name ? ": " + name : "")), encodeURIComponent(t + (name ? "\n\n" + name : "")));
        count("contact", "Contact us", true);
      });
    }
    send("wGmail", function (to, su, body) { return "https://mail.google.com/mail/?view=cm&fs=1&to=" + to + "&su=" + su + "&body=" + body; });
    send("wMail", function (to, su, body) { return "mailto:" + to + "?subject=" + su + "&body=" + body.replace(/%0A/g, "%0D%0A"); });
    text.addEventListener("input", function () { byId("wStatus").textContent = ""; });
    box.hidden = false;
  })();
  document.querySelectorAll("[data-mail]").forEach(function (a) { a.addEventListener("click", function () { count("contact", "Contact us", true); }); });
  if (byId("mailCopy")) byId("mailCopy").addEventListener("click", function () {
    var box = byId("mailAddr");
    Promise.resolve(navigator.clipboard ? navigator.clipboard.writeText(box.textContent) : Promise.reject()).then(function () {
      byId("mailStatus").textContent = "Address copied.";
    }, function () { window.getSelection().selectAllChildren(box); byId("mailStatus").textContent = "The address is selected, please copy it."; });
  });
  document.addEventListener("click", clicked); document.addEventListener("auxclick", clicked);
  // TOTAL-ში გამოყენებებიც შედის, ამიტომ ნახვები = TOTAL - 2 * usage. usage 404-ია, სანამ პირველი გამოყენება არ იქნება.
  function total(name) {
    return fetch(STATS + "/counter/" + name + ".json").then(function (r) {
      if (r.status === 404) return 0;
      if (!r.ok) throw new Error(r.status);
      return r.json().then(function (d) { return Number(String(d.count).replace(/\D/g, "")); });
    });
  }
  if (window.fetch && window.Promise) Promise.all([total("TOTAL"), total("usage")]).then(function (n) {
    var stat = { views: Math.max(n[0] - 2 * n[1], 0), uses: n[1] };
    document.querySelectorAll("[data-stat]").forEach(function (b) { b.textContent = String(stat[b.dataset.stat]).replace(/\B(?=(\d{3})+$)/g, "\u00a0"); });
    byId("views").hidden = byId("eyeBox").hidden = false;
  }).catch(function () {});

  // რედაქტორი იტვირთება მხოლოდ მფლობელის ბრაუზერში ან მისამართით #edit
  var loaded = false;
  function maybeEditor() {
    var key = null; try { key = localStorage.getItem("editorKey"); } catch (e) {}
    if (EN || loaded || (!key && location.hash !== "#edit")) return;
    loaded = true; document.body.appendChild(el("script", { src: "/js/editor.js" }));
  }
  window.addEventListener("hashchange", maybeEditor); maybeEditor();
})();

// პატარა მინიშნებები: ჩნდება კურსორის მიტანისას ან კლავიატურით გადასვლისას
(function () {
  const TIPS = [
    ['.file .btn', "The full text opens right here, nothing is downloaded."],
    ['.file .print', "Opens the PDF. Print it and fill it in by hand."],
    ['.file .fill', "The file is saved to your computer. Edit it or fill it in, then save it."],
    ['a[href*="?plan="]', "Adds the tool to your school planner: set a date and status."],
    ['[data-share]', "Send the link to this page to a colleague."],
    ['.steps a[href$="/assess.html"], .hero .btn', "Answer 12 statements and see where to start."],
    ['.steps a[href$="#reflect"]', "Answer four questions about one specific case."],
    ['.steps a[href*="intervention"]', "Choose one change, a responsible person and a deadline."],
    ['.steps a[href$="#planner"]', "Record an activity and mark what is done."],
    ['#pTitle', "Write briefly: what you will do and in which class."],
    ['#pNote', "What worked and what changed. Do not write student names."],
    ['#planCsv', "Download the table and send it to the mentor."],
    ['#find', "Type a word, for example: feedback."],
    ['#bell', "Shows the latest materials."],
    ['#writeBtn', "Have a question? Write to the mentor."]
  ];
  const tip = document.createElement("div"); let cur = null, timer = 0, keys = false, off = null; // off: დაჭერის ან Esc-ის შემდეგ აღარ ბრუნდება, სანამ კურსორი არ გავა
  tip.className = "tip"; tip.id = "tip"; tip.setAttribute("role", "tooltip"); tip.hidden = true; document.body.append(tip);
  function find(n) {
    if (!n || !n.closest) return null;
    for (const x of TIPS) { const el = n.closest(x[0]); if (el) return [el, x[1]]; }
    return null;
  }
  function hide() { clearTimeout(timer); if (cur) cur.removeAttribute("aria-describedby"); cur = null; keys = false; tip.hidden = true; }
  function show(f, wait) {
    if (cur === f[0]) return;
    hide(); cur = f[0];
    timer = setTimeout(function () {
      if (!cur || !cur.isConnected) return;
      tip.textContent = f[1]; tip.hidden = false; cur.setAttribute("aria-describedby", "tip");
      const r = cur.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight, W = document.documentElement.clientWidth;
      const top = r.top - h - 10, up = top > 76 || r.bottom + h + 10 > innerHeight;
      tip.style.left = Math.max(8, Math.min(W - w - 8, r.left + Math.min(r.width, 320) / 2 - w / 2)) + "px";
      tip.style.top = (up ? top : r.bottom + 10) + "px";
    }, wait);
  }
  document.addEventListener("pointermove", function (e) {
    if (e.pointerType !== "mouse") return;
    const f = find(e.target);
    if (f && f[0] === off) return;
    off = null;
    if (f) show(f, 250); else if (!keys) hide();
  }, { passive: true });
  document.addEventListener("focusin", function (e) { const f = find(e.target); if (f && e.target.matches(":focus-visible")) { show(f, 0); keys = true; } else hide(); });
  document.addEventListener("focusout", hide);
  document.addEventListener("pointerdown", function (e) { const f = find(e.target); off = f && f[0]; hide(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") { off = cur; hide(); } });
  document.documentElement.addEventListener("pointerleave", hide);
  addEventListener("scroll", function () { const f = keys && find(cur); hide(); if (f) { show(f, 150); keys = true; } }, { passive: true });
})();
