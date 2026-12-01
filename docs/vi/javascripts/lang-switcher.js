(function () {
  const MODULE_PREFIXES = [
    "01-introduction-to-genetics",
    "02-diagnostic-techniques",
    "03-cardiovascular-diseases",
    "04-hereditary-cancer",
    "05-sensory-organs",
    "06-endocrine-diseases",
    "07-neurological-diseases",
    "08-nephrourological-diseases",
    "09-pediatric-diseases",
    "10-miscellaneous",
    "11-ai-in-diagnosis",
    "12-ai-patient-management"
  ];

  function getCurrentLang() {
    const htmlLang = (document.documentElement.getAttribute("lang") || "").toLowerCase();
    if (htmlLang.startsWith("vi")) return "vi";
    if (/\/vi(\/|$)/.test(window.location.pathname)) return "vi";
    return "en";
  }

  function ensureTrailingSlash(path) {
    if (!path) return "/";
    return path.endsWith("/") ? path : path + "/";
  }

  function detectSiteBases(currentLang) {
    // Primary method: inspect Material's header logo link, which always points to the current build root
    const logoLink = document.querySelector(".md-header__button.md-logo[href]");
    if (logoLink && logoLink.href) {
      try {
        const rootUrl = new URL(logoLink.href, window.location.href);
        let rootPath = rootUrl.pathname.replace(/\/index\.html$/i, "");
        rootPath = ensureTrailingSlash(rootPath);

        if (currentLang === "vi") {
          const viBase = rootPath;
          const enBase = viBase.replace(/\/vi\/$/, "/") || "/";
          return { enBase, viBase };
        }
        const enBase = rootPath;
        const viBase = enBase + "vi/";
        return { enBase, viBase };
      } catch (_) {}
    }

    // Fallback method: inspect pathname for /vi/ or known module folders
    let pathname = window.location.pathname.replace(/\/index\.html$/i, "");
    if (currentLang === "vi") {
      const viIdx = pathname.indexOf("/vi/");
      if (viIdx !== -1) {
        const enBase = ensureTrailingSlash(pathname.slice(0, viIdx + 1));
        return { enBase, viBase: enBase + "vi/" };
      }
      if (pathname.endsWith("/vi")) {
        const enBase = ensureTrailingSlash(pathname.slice(0, -3) || "/");
        return { enBase, viBase: enBase + "vi/" };
      }
      return { enBase: "/", viBase: "/vi/" };
    }

    for (const mod of MODULE_PREFIXES) {
      const marker = "/" + mod + "/";
      const idx = pathname.indexOf(marker);
      if (idx !== -1) {
        const enBase = ensureTrailingSlash(pathname.slice(0, idx + 1));
        return { enBase, viBase: enBase + "vi/" };
      }
    }

    return { enBase: "/", viBase: "/vi/" };
  }

  function buildTargetUrl(targetLang) {
    const currentLang = getCurrentLang();
    if (targetLang === currentLang) return null;

    const { enBase, viBase } = detectSiteBases(currentLang);
    let currentPath = window.location.pathname.replace(/\/index\.html$/i, "");
    currentPath = ensureTrailingSlash(currentPath);

    const activeBase = currentLang === "vi" ? viBase : enBase;
    let relPath = "";

    if (currentPath.startsWith(activeBase)) {
      relPath = currentPath.slice(activeBase.length);
    } else {
      // Secondary fallback: extract canonical module/lesson segment if present
      for (const mod of MODULE_PREFIXES) {
        const idx = currentPath.indexOf("/" + mod + "/");
        if (idx !== -1) {
          relPath = currentPath.slice(idx + 1);
          break;
        }
      }
    }

    relPath = relPath.replace(/^\/+/, "");
    const targetBase = targetLang === "vi" ? viBase : enBase;
    return targetBase + relPath;
  }

  function mountLanguageSwitcher() {
    const headerInner = document.querySelector(".md-header__inner");
    if (!headerInner) return;

    const existing = document.getElementById("ag-lang-switcher");
    if (existing) existing.remove();

    const currentLang = getCurrentLang();
    const wrapper = document.createElement("div");
    wrapper.id = "ag-lang-switcher";
    wrapper.className = "ag-lang-switcher";
    wrapper.setAttribute("role", "group");
    wrapper.setAttribute(
      "aria-label",
      currentLang === "vi" ? "Chọn ngôn ngữ giao diện" : "Select interface language"
    );

    const langs = [
      { code: "en", label: "EN", title: "Switch to English" },
      { code: "vi", label: "VI", title: "Chuyển sang Tiếng Việt" }
    ];

    langs.forEach((item) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ag-lang-btn" + (currentLang === item.code ? " is-active" : "");
      btn.textContent = item.label;
      btn.title = item.title;
      btn.setAttribute("aria-pressed", currentLang === item.code ? "true" : "false");

      if (currentLang !== item.code) {
        btn.addEventListener("click", function (event) {
          event.preventDefault();
          event.stopPropagation();
          const targetUrl = buildTargetUrl(item.code);
          if (targetUrl) {
            // Full page navigation guarantees 100% reload of sidebar, search index, TOC, and UI strings
            window.location.assign(targetUrl);
          }
        });
      }

      wrapper.appendChild(btn);
    });

    // Place cleanly right before theme toggle (palette form) or search control
    const paletteForm = headerInner.querySelector("form.md-header__option");
    const searchTrigger = headerInner.querySelector("label[for='__search'], .md-search");
    const insertBeforeEl = paletteForm || searchTrigger || null;

    if (insertBeforeEl && insertBeforeEl.parentNode === headerInner) {
      headerInner.insertBefore(wrapper, insertBeforeEl);
    } else {
      headerInner.appendChild(wrapper);
    }
  }

  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(mountLanguageSwitcher);
  } else {
    document.addEventListener("DOMContentLoaded", mountLanguageSwitcher);
  }
})();
