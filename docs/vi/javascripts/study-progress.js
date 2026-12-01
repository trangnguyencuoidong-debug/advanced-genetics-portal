(function () {
  const STORAGE_KEY = "adv_genetics_completed_lessons_v1";

  const EXPECTED_LESSONS = [
    "/01-introduction-to-genetics/01-dna-gene-expression",
    "/01-introduction-to-genetics/02-chromosomopathies",
    "/01-introduction-to-genetics/03-mendelian-inheritance",
    "/01-introduction-to-genetics/04-non-mendelian-epigenetics",
    "/01-introduction-to-genetics/05-counseling-and-ethics",
    "/02-diagnostic-techniques/01-fish-qfpcr-cgh-array",
    "/02-diagnostic-techniques/02-sanger-dpcr-ngs",
    "/02-diagnostic-techniques/03-mlpa-tppcr-cfdna",
    "/03-cardiovascular-diseases/01-cardiomyopathies",
    "/03-cardiovascular-diseases/02-aortic-aneurysms",
    "/03-cardiovascular-diseases/03-channelopathies",
    "/03-cardiovascular-diseases/04-congenital-cardiac",
    "/04-hereditary-cancer/01-hboc",
    "/04-hereditary-cancer/02-lynch-syndrome",
    "/04-hereditary-cancer/03-polyposis-and-others",
    "/05-sensory-organs/01-ocular-genetics",
    "/05-sensory-organs/02-hearing-loss",
    "/06-endocrine-diseases/01-diabetes-growth-gonadal",
    "/06-endocrine-diseases/02-adrenal-metabolic-tumors",
    "/07-neurological-diseases/01-neuropathies-ataxias-movement",
    "/07-neurological-diseases/02-muscular-dystrophies",
    "/07-neurological-diseases/03-dementia-als-cadasil",
    "/08-nephrourological-diseases/01-renal-parenchymal-ahus",
    "/08-nephrourological-diseases/02-malformations-gonadal-cancer",
    "/09-pediatric-diseases/01-dysmorphology-neurodevelopment",
    "/09-pediatric-diseases/02-metabolic-rasopathies",
    "/09-pediatric-diseases/03-oi-leukodystrophies-cf",
    "/10-miscellaneous/01-hematology-metabolic-immune",
    "/10-miscellaneous/02-autoimmune-storage-vascular",
    "/11-ai-in-diagnosis/01-tools-algorithms-multimodal",
    "/11-ai-in-diagnosis/02-datasets-visualization-security",
    "/11-ai-in-diagnosis/03-ml-imaging-nlp",
    "/11-ai-in-diagnosis/04-validation-rare-challenges",
    "/12-ai-patient-management/01-treatment-indicators-wearables",
    "/12-ai-patient-management/02-procedures-adaptive-protocols",
    "/12-ai-patient-management/03-services-emergencies-outcomes"
  ];

  const EXPECTED_SET = new Set(EXPECTED_LESSONS);

  const I18N = {
    en: {
      overallLabel: "Study Progress",
      lessonsCompleted: (done, total) => `${done} / ${total} lessons completed`,
      modulePill: (done, total) => `Module: ${done}/${total}`,
      markComplete: "Mark Lesson as Completed",
      completed: "Completed ✓",
      exportBtn: "Export Progress",
      importBtn: "Import Progress",
      exportToast: "Progress exported to JSON.",
      importToast: (n) => `Imported ${n} completed lessons.`,
      importError: "Invalid JSON progress file.",
      moduleCardCount: (done, total) => `${done} / ${total} completed`,
      tickAria: "Completed"
    },
    vi: {
      overallLabel: "Tiến độ Học tập",
      lessonsCompleted: (done, total) => `Đã hoàn thành ${done} / ${total} bài học`,
      modulePill: (done, total) => `Mô-đun này: ${done}/${total}`,
      markComplete: "Đánh dấu đã học xong",
      completed: "Đã hoàn thành ✓",
      exportBtn: "Xuất Tiến độ (JSON)",
      importBtn: "Nhập Tiến độ (JSON)",
      exportToast: "Đã xuất tệp tiến độ JSON.",
      importToast: (n) => `Đã nhập ${n} bài học hoàn thành.`,
      importError: "Tệp JSON tiến độ không hợp lệ.",
      moduleCardCount: (done, total) => `Hoàn thành ${done} / ${total} bài`,
      tickAria: "Đã hoàn thành"
    }
  };

  function getLang() {
    const htmlLang = (document.documentElement.getAttribute("lang") || "").toLowerCase();
    if (htmlLang.startsWith("vi")) return "vi";
    if (/\/vi(\/|$)/.test(window.location.pathname)) return "vi";
    return "en";
  }

  function t() {
    return I18N[getLang()] || I18N.en;
  }

  /**
   * Canonicalizes any EN, VI, or subpath-prefixed URL to its standard slug:
   * e.g. "/repo/vi/03-cardiovascular-diseases/01-cardiomyopathies/"
   *   -> "/03-cardiovascular-diseases/01-cardiomyopathies"
   */
  function normalizePath(inputPath) {
    let pathname = "";
    try {
      const url = new URL(inputPath, window.location.href);
      pathname = url.pathname;
    } catch (_) {
      pathname = String(inputPath || "/");
    }

    pathname = pathname
      .replace(/[?#].*$/, "")
      .replace(/\/index\.html$/i, "")
      .replace(/\/+$/, "");

    // Match canonical lesson slug regardless of /vi/ or hosting subpath prefix
    for (const expected of EXPECTED_LESSONS) {
      if (pathname === expected || pathname.endsWith(expected)) {
        return expected;
      }
    }

    // Strip leading /vi if on home page or unrecognized path
    pathname = pathname.replace(/^.*\/vi$/, "/");
    return pathname || "/";
  }

  function getLessonKey() {
    return normalizePath(window.location.pathname);
  }

  function isLessonPage() {
    return EXPECTED_SET.has(getLessonKey());
  }

  function getModuleSlug(lessonKey) {
    const match = String(lessonKey || "").match(/^\/([^/]+)\//);
    return match ? match[1] : null;
  }

  function getModuleStats(moduleSlug, completedSet) {
    const prefix = "/" + moduleSlug + "/";
    const modLessons = EXPECTED_LESSONS.filter((p) => p.startsWith(prefix));
    const done = modLessons.filter((p) => completedSet.has(p)).length;
    const total = modLessons.length;
    const pct = total > 0 ? Math.round((done / total) * 100) : 0;
    return { done, total, pct };
  }

  function loadCompleted() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      const parsed = raw ? JSON.parse(raw) : [];
      if (!Array.isArray(parsed)) return new Set();
      const normalized = parsed
        .map(normalizePath)
        .filter((slug) => EXPECTED_SET.has(slug));
      return new Set(normalized);
    } catch (_) {
      return new Set();
    }
  }

  function saveCompleted(setObj) {
    try {
      const clean = Array.from(setObj).filter((slug) => EXPECTED_SET.has(slug));
      localStorage.setItem(STORAGE_KEY, JSON.stringify(clean));
    } catch (_) {}
  }

  function updateSidebarTicks(completedSet) {
    const labels = t();
    const currentKey = getLessonKey();
    const navAnchors = Array.from(
      document.querySelectorAll(".md-nav--primary a[href]")
    ).filter((a) => !a.closest(".md-nav--secondary"));

    navAnchors.forEach((a) => {
      const href = a.getAttribute("href");
      if (!href || href.startsWith("#")) return;

      let resolvedUrl;
      try {
        resolvedUrl = new URL(href, window.location.href);
      } catch (_) {
        return;
      }
      // Skip external links and same-page #hash heading anchors
      if (resolvedUrl.origin !== window.location.origin || resolvedUrl.hash) return;

      const clean = normalizePath(resolvedUrl.pathname);
      const existingTick = a.querySelector(".ag-nav-tick");
      if (existingTick) existingTick.remove();
      a.classList.remove("ag-nav-completed");
      a.removeAttribute("data-ag-completed");

      if (EXPECTED_SET.has(clean) && completedSet.has(clean)) {
        const tick = document.createElement("span");
        tick.className = "ag-nav-tick";
        tick.textContent = "✓";
        tick.setAttribute("aria-label", labels.tickAria);
        const ellipsis = a.querySelector(".md-ellipsis");
        (ellipsis || a).appendChild(tick);
        a.classList.add("ag-nav-completed");
        a.setAttribute("data-ag-completed", "true");
      }
    });

    // Also update Material's active <label class="md-nav__link md-nav__link--active"> (used in mobile/tablet drawers)
    const activeLabels = Array.from(
      document.querySelectorAll(".md-nav--primary label.md-nav__link--active")
    ).filter((lbl) => !lbl.closest(".md-nav--secondary"));
    activeLabels.forEach((lbl) => {
      const existingTick = lbl.querySelector(".ag-nav-tick");
      if (existingTick) existingTick.remove();
      lbl.classList.remove("ag-nav-completed");
      lbl.removeAttribute("data-ag-completed");

      if (EXPECTED_SET.has(currentKey) && completedSet.has(currentKey)) {
        const tick = document.createElement("span");
        tick.className = "ag-nav-tick";
        tick.textContent = "✓";
        tick.setAttribute("aria-label", labels.tickAria);
        const ellipsis = lbl.querySelector(".md-ellipsis");
        (ellipsis || lbl).appendChild(tick);
        lbl.classList.add("ag-nav-completed");
        lbl.setAttribute("data-ag-completed", "true");
      }
    });
  }

  function hydrateDashboardCards(completedSet) {
    const labels = t();
    const cards = Array.from(document.querySelectorAll("[data-ag-module]"));

    cards.forEach((card) => {
      const modSlug = card.getAttribute("data-ag-module");
      if (!modSlug) return;

      const { done, total, pct } = getModuleStats(modSlug, completedSet);
      const textEl = card.querySelector(".ag-mod-progress-text");
      const pctEl = card.querySelector(".ag-mod-progress-pct");
      const fillEl = card.querySelector(".ag-mod-progress-fill");

      if (textEl) textEl.textContent = labels.moduleCardCount(done, total);
      if (pctEl) pctEl.textContent = `${pct}%`;
      if (fillEl) fillEl.style.width = `${pct}%`;

      if (total > 0 && done === total) {
        card.classList.add("is-module-done");
      } else {
        card.classList.remove("is-module-done");
      }
    });

    // Hydrate KPI completed metric on Home Dashboard if present
    const kpiCompleted = document.querySelector("[data-ag-kpi='completed']");
    if (kpiCompleted) {
      const total = EXPECTED_LESSONS.length;
      const done = EXPECTED_LESSONS.filter((p) => completedSet.has(p)).length;
      kpiCompleted.textContent = `${done} / ${total}`;
    }
  }

  function renderUI(statusMessage) {
    const labels = t();
    const completed = loadCompleted();
    const total = EXPECTED_LESSONS.length;
    const validCompletedCount = EXPECTED_LESSONS.filter((p) => completed.has(p)).length;
    const pct = total > 0 ? Math.round((validCompletedCount / total) * 100) : 0;

    updateSidebarTicks(completed);
    hydrateDashboardCards(completed);

    const oldBox = document.getElementById("ag-study-progress-widget");
    if (oldBox) oldBox.remove();

    const anchor = document.getElementById("ag-progress-anchor");
    const content =
      document.querySelector(".md-content__inner") ||
      document.querySelector("article") ||
      document.querySelector("main");
    const h1 = content ? content.querySelector("h1") : null;

    if (!anchor && (!content || !h1)) return;

    const currentKey = getLessonKey();
    const onLesson = isLessonPage();
    const currentDone = completed.has(currentKey);
    const currentModuleSlug = onLesson ? getModuleSlug(currentKey) : null;
    const currentModStats = currentModuleSlug
      ? getModuleStats(currentModuleSlug, completed)
      : null;

    const box = document.createElement("section");
    box.id = "ag-study-progress-widget";
    box.className = "ag-progress-box";
    box.setAttribute("aria-label", labels.overallLabel);

    const modulePillHtml = currentModStats
      ? `<span class="ag-progress-module-pill">${labels.modulePill(
          currentModStats.done,
          currentModStats.total
        )}</span>`
      : "";

    box.innerHTML = `
      <div class="ag-progress-header">
        <div class="ag-progress-title-group">
          <span class="ag-progress-label">${labels.overallLabel}</span>
          <span class="ag-progress-sub">${labels.lessonsCompleted(validCompletedCount, total)}</span>
          ${modulePillHtml}
        </div>
        <span class="ag-progress-pct">${pct}%</span>
      </div>
      <div class="ag-progress-track" role="progressbar" aria-valuenow="${pct}" aria-valuemin="0" aria-valuemax="100">
        <div class="ag-progress-fill" style="width: ${pct}%;"></div>
      </div>
      <div class="ag-actions-row"></div>
    `;

    const actionsRow = box.querySelector(".ag-actions-row");

    if (onLesson) {
      const toggleBtn = document.createElement("button");
      toggleBtn.type = "button";
      toggleBtn.className = "ag-btn " + (currentDone ? "is-completed" : "is-primary");
      toggleBtn.textContent = currentDone ? labels.completed : labels.markComplete;
      toggleBtn.addEventListener("click", function () {
        const latest = loadCompleted();
        if (latest.has(currentKey)) {
          latest.delete(currentKey);
        } else {
          latest.add(currentKey);
        }
        saveCompleted(latest);
        renderUI();
      });
      actionsRow.appendChild(toggleBtn);
    }

    const exportBtn = document.createElement("button");
    exportBtn.type = "button";
    exportBtn.className = "ag-btn";
    exportBtn.textContent = labels.exportBtn;
    exportBtn.addEventListener("click", function () {
      const dataStr = JSON.stringify(Array.from(loadCompleted()), null, 2);
      const blob = new Blob([dataStr], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "genetics-study-progress.json";
      document.body.appendChild(a);
      a.click();
      a.remove();
      URL.revokeObjectURL(url);
      renderUI(labels.exportToast);
    });
    actionsRow.appendChild(exportBtn);

    const importInput = document.createElement("input");
    importInput.type = "file";
    importInput.accept = "application/json,.json";
    importInput.style.display = "none";
    importInput.addEventListener("change", function (e) {
      const file = e.target.files && e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = function (ev) {
        try {
          const arr = JSON.parse(ev.target.result);
          if (Array.isArray(arr)) {
            const validSet = new Set(
              arr.map(normalizePath).filter((slug) => EXPECTED_SET.has(slug))
            );
            saveCompleted(validSet);
            renderUI(labels.importToast(validSet.size));
          } else {
            renderUI(labels.importError);
          }
        } catch (_) {
          renderUI(labels.importError);
        }
      };
      reader.readAsText(file);
    });

    const importBtn = document.createElement("button");
    importBtn.type = "button";
    importBtn.className = "ag-btn";
    importBtn.textContent = labels.importBtn;
    importBtn.addEventListener("click", function () {
      importInput.value = "";
      importInput.click();
    });

    actionsRow.appendChild(importInput);
    actionsRow.appendChild(importBtn);

    if (statusMessage) {
      const msg = document.createElement("span");
      msg.className = "ag-status-msg";
      msg.setAttribute("role", "status");
      msg.textContent = statusMessage;
      actionsRow.appendChild(msg);
    }

    if (anchor) {
      anchor.innerHTML = "";
      anchor.appendChild(box);
    } else if (h1) {
      h1.insertAdjacentElement("afterend", box);
    }
  }

  function onPageReady() {
    renderUI();
    // Gently re-typeset MathJax 3 equations after Material instant navigation
    if (window.MathJax && typeof window.MathJax.typesetPromise === "function") {
      window.MathJax.typesetPromise().catch(function () {});
    }
  }

  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(onPageReady);
  } else {
    document.addEventListener("DOMContentLoaded", onPageReady);
  }
})();
