(function () {
  "use strict";
  var LEVELS = ["ჯერ არ გვაქვს", "დავიწყეთ", "ხშირად ვაკეთებთ", "მუდმივი პრაქტიკაა"];
  var AREAS = [
    { name: "მართვა და საერთო ხედვა", items: [
      "სკოლის განვითარების პრიორიტეტები ყველა თანამშრომლისთვის გასაგებია.",
      "გადაწყვეტილებებს მონაცემებსა და მტკიცებულებებზე დაყრდნობით ვიღებთ.",
      "მასწავლებლები მონაწილეობენ სკოლის გეგმის შედგენასა და გადახედვაში."],
      ask: ["რომელი ბოლო გადაწყვეტილება მივიღეთ მტკიცებულებების გარეშე და რა შედეგი მოჰყვა?", "როგორ გავიგებთ, რომ ჩვენი პრიორიტეტები ყველას ერთნაირად ესმის?"] },
    { name: "სწავლება და სწავლა", items: [
      "მასწავლებლები ერთმანეთის გაკვეთილებს ესწრებიან და განიხილავენ.",
      "მოსწავლეთა შედეგების ანალიზი სწავლების დაგეგმვაზე აისახება.",
      "მოსწავლეები საკუთარ სწავლას თავადაც აფასებენ."],
      ask: ["რა შევცვალეთ სწავლებაში მოსწავლეთა ბოლო შედეგების მიხედვით?", "რა უშლის ხელს მასწავლებლებს, დაესწრონ ერთმანეთის გაკვეთილებს?"] },
    { name: "რეფლექსია და უკუკავშირი", items: [
      "გუნდური რეფლექსიისთვის რეგულარულად გამოვყოფთ დროს.",
      "უკუკავშირი კონკრეტულია და შემდეგ ნაბიჯს აჩვენებს.",
      "სირთულეებზე ღიად ვსაუბრობთ და დამნაშავეს არ ვეძებთ."],
      ask: ["ბოლო უკუკავშირის შემდეგ რა შეიცვალა პრაქტიკაში?", "რა გვჭირდება, რომ სირთულეებზე საუბარი უსაფრთხო იყოს?"] },
    { name: "დაგეგმვა და მონიტორინგი", items: [
      "თითოეულ აქტივობას ჰყავს პასუხისმგებელი პირი და აქვს ვადა.",
      "აქტივობის შედეგს წინასწარ შეთანხმებული ნიშნებით ვამოწმებთ.",
      "შესრულებულ სამუშაოს მტკიცებულებებით ვადასტურებთ."],
      ask: ["რომელი დაგეგმილი აქტივობა დარჩა შეუსრულებელი და რატომ?", "რა მტკიცებულება დაგვარწმუნებს, რომ აქტივობამ შედეგი მოიტანა?"] }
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

  // მენიუ
  var menu = document.querySelector(".menu"), nav = document.getElementById("nav");
  function setMenu(open) { menu.setAttribute("aria-expanded", open); nav.classList.toggle("open", open); }
  menu.addEventListener("click", function () { setMenu(menu.getAttribute("aria-expanded") !== "true"); });
  nav.addEventListener("click", function (e) { if (e.target.tagName === "A") setMenu(false); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });

  // თვითშეფასება
  var form = document.getElementById("assessForm"), result = document.getElementById("result");
  var answers = store.get("assess"), total = AREAS.length * 3;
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
    el("button", { class: "btn", type: "submit", text: "შედეგის ნახვა" }), status]));
  function progress() { status.textContent = "შევსებულია " + Object.keys(answers).length + " / " + total; }
  progress();
  form.addEventListener("change", function (e) {
    answers[e.target.name] = Number(e.target.value);
    document.getElementById(e.target.name).classList.remove("missing");
    store.set("assess", answers); progress(); result.hidden = true;
  });
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var missing = Array.prototype.filter.call(form.querySelectorAll("fieldset"), function (f) {
      f.classList.toggle("missing", !answers[f.id]); return !answers[f.id];
    });
    if (missing.length) {
      status.textContent = "უპასუხოდ დარჩა " + missing.length + " დებულება. ისინი მონიშნულია.";
      missing[0].querySelector("input").focus(); return;
    }
    progress(); showResult();
  });
  function showResult() {
    var scores = AREAS.map(function (area, a) {
      return {
        name: document.querySelector("[data-edit=area" + a + "]").textContent,
        ask: Array.prototype.map.call(document.querySelectorAll("#asks" + a + " li"), function (li) { return li.textContent; }).filter(Boolean),
        sum: answers["q" + a + "_0"] + answers["q" + a + "_1"] + answers["q" + a + "_2"]
      };
    });
    var min = Math.min.apply(null, scores.map(function (s) { return s.sum; }));
    var low = scores.filter(function (s) { return s.sum === min; });
    result.textContent = "";
    result.appendChild(el("h3", { text: "თქვენი შედეგი" }));
    scores.forEach(function (s) {
      var fill = el("i"); fill.style.width = (s.sum / 12 * 100) + "%";
      result.appendChild(el("div", { class: "meter" + (s.sum === min && min < 12 ? " low" : "") }, [
        el("span", { text: s.name }), el("b", { text: s.sum + " / 12" }),
        el("div", { class: "track", "aria-hidden": "true" }, [fill])]));
    });
    if (min === 12) {
      result.appendChild(el("p", { text: "ყველა მიმართულება უმაღლესად შეაფასეთ. განიხილეთ გუნდში, რა მტკიცებულებები ადასტურებს ამ შეფასებას." }));
    } else {
      result.appendChild(el("h4", { text: "საიდან დაიწყოთ განხილვა" }));
      low.forEach(function (s) {
        result.appendChild(el("p", { class: "lowname", text: s.name }));
        result.appendChild(el("ul", {}, s.ask.map(function (q) { return el("li", { text: q }); })));
      });
    }
    var print = el("button", { class: "btn", type: "button", text: "ამობეჭდვა ან PDF" });
    print.addEventListener("click", function () { window.print(); });
    var reset = el("button", { class: "quiet", type: "button", text: "თავიდან დაწყება" });
    reset.addEventListener("click", function () {
      answers = {}; store.del("assess"); form.reset(); progress(); result.hidden = true;
      document.getElementById("assess").scrollIntoView();
    });
    result.appendChild(el("div", { class: "row" }, [print, reset]));
    result.hidden = false; result.focus({ preventScroll: true }); result.scrollIntoView({ block: "start" });
  }

  // რეფლექსია
  var rf = document.getElementById("reflectForm"), rs = document.getElementById("reflectStatus");
  var areas = Array.prototype.slice.call(rf.querySelectorAll("textarea")), notes = store.get("reflect");
  areas.forEach(function (t) { t.value = notes[t.id] || ""; });
  rf.addEventListener("input", function (e) { notes[e.target.id] = e.target.value; store.set("reflect", notes); rs.textContent = ""; });
  rf.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!areas.some(function (t) { return t.value.trim(); })) { rs.textContent = "ჯერ უპასუხეთ ერთ კითხვას მაინც."; areas[0].focus(); return; }
    var text = "რეფლექსიის ფურცელი\r\n\r\n" + areas.map(function (t) {
      return rf.querySelector("label[for=" + t.id + "]").textContent + "\r\n" + (t.value.trim() || "-");
    }).join("\r\n\r\n");
    var url = URL.createObjectURL(new Blob(["\ufeff" + text], { type: "text/plain;charset=utf-8" }));
    var a = el("a", { href: url, download: "refleqsia.txt" });
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
    rs.textContent = "ფაილი ჩამოიტვირთა.";
  });
  document.getElementById("clearReflect").addEventListener("click", function () {
    if (!areas.some(function (t) { return t.value; }) || !window.confirm("წავშალოთ ჩანაწერი?")) return;
    notes = {}; store.del("reflect"); rf.reset(); rs.textContent = "ჩანაწერი წაიშალა.";
  });

  // სკოლები
  var list = document.getElementById("schoolList");
  (window.SCHOOLS || []).forEach(function (s, i) {
    list.appendChild(el("li", { "data-link": "link" + i, "data-url": s.link }, [
      el("h3", { text: s.name, "data-edit": "school" + i }), el("div", { class: "door" })]));
  });

  // ფანქრით შეცვლილი ტექსტები (js/content.js) ანაცვლებს საწყისს
  function apply(content) {
    document.querySelectorAll("[data-edit]").forEach(function (n) {
      if (typeof content[n.dataset.edit] === "string") n.textContent = content[n.dataset.edit];
    });
    document.querySelectorAll("[data-link]").forEach(function (n) {
      if (typeof content[n.dataset.link] === "string") n.dataset.url = content[n.dataset.link];
      var door = n.querySelector(".door"); door.textContent = "";
      door.appendChild(/^https:\/\//.test(n.dataset.url)
        ? el("a", { href: n.dataset.url, target: "_blank", rel: "noopener", text: "სამუშაო სივრცის გახსნა" })
        : el("span", { text: "სივრცე მზადდება" }));
    });
  }
  apply(window.CONTENT || {});
  window.SITE = { apply: apply, el: el };

  // რედაქტორი იტვირთება მხოლოდ მფლობელის ბრაუზერში ან მისამართით #edit
  var loaded = false;
  function maybeEditor() {
    var key = null; try { key = localStorage.getItem("editorKey"); } catch (e) {}
    if (loaded || (!key && location.hash !== "#edit")) return;
    loaded = true; document.body.appendChild(el("script", { src: "js/editor.js" }));
  }
  window.addEventListener("hashchange", maybeEditor); maybeEditor();
})();
