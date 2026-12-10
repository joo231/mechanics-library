/* Unique library interactions: compare tray + signal lab */
(function () {
  const COMPARE_KEY = "ml-compare";

  function readCompare() {
    try {
      return JSON.parse(localStorage.getItem(COMPARE_KEY) || "[]");
    } catch {
      return [];
    }
  }

  function writeCompare(list) {
    localStorage.setItem(COMPARE_KEY, JSON.stringify(list.slice(0, 2)));
    renderCompare();
  }

  function renderCompare() {
    const tray = document.getElementById("compare-tray");
    if (!tray) return;
    const list = readCompare();
    if (!list.length) {
      tray.hidden = true;
      return;
    }
    tray.hidden = false;
    tray.innerHTML =
      '<div class="compare-inner"><strong>Сравнение</strong> ' +
      list
        .map(
          (item) =>
            `<a class="compare-chip" href="${item.url}">${item.title}</a>`
        )
        .join(" · ") +
      (list.length === 2
        ? ` <button type="button" class="btn tiny" id="compare-open">Рядом</button>`
        : "") +
      ` <button type="button" class="btn tiny ghost" id="compare-clear">Очистить</button></div>`;
    const clear = document.getElementById("compare-clear");
    if (clear) clear.onclick = () => writeCompare([]);
    const open = document.getElementById("compare-open");
    if (open) {
      open.onclick = () => {
        const [a, b] = readCompare();
        if (a && b) window.open(a.url, "_blank");
        if (b) setTimeout(() => window.open(b.url, "_blank"), 200);
      };
    }
  }

  function bindCompareButtons() {
    document.querySelectorAll("[data-compare]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.preventDefault();
        e.stopPropagation();
        const item = {
          title: btn.getAttribute("data-title") || "Карточка",
          url: btn.getAttribute("data-url") || "#",
        };
        const list = readCompare().filter((x) => x.url !== item.url);
        list.push(item);
        writeCompare(list);
        btn.classList.add("is-on");
      });
    });
  }

  function initSignalLab() {
    const root = document.getElementById("signal-lab");
    if (!root) return;
    const warn = root.querySelector("[data-warn]");
    const hit = root.querySelector("[data-hit]");
    const lag = root.querySelector("#signal-lag");
    const lagOut = root.querySelector("#signal-lag-out");
    const log = root.querySelector("[data-log]");
    let armed = false;
    let warnAt = 0;

    function setLagLabel() {
      lagOut.textContent = lag.value + " мс";
    }
    lag.addEventListener("input", setLagLabel);
    setLagLabel();

    warn.addEventListener("click", () => {
      armed = true;
      warnAt = performance.now();
      warn.classList.add("is-flash");
      setTimeout(() => warn.classList.remove("is-flash"), 180);
      log.textContent = "Намёк дан. Ждём удар…";
    });

    hit.addEventListener("click", () => {
      if (!armed) {
        log.textContent = "Сначала дайте намёк — иначе удар «внезапный».";
        return;
      }
      const delta = Math.round(performance.now() - warnAt);
      const need = Number(lag.value);
      armed = false;
      hit.classList.add("is-flash");
      setTimeout(() => hit.classList.remove("is-flash"), 180);
      if (delta < need) {
        log.textContent =
          "Удар через " + delta + " мс. Слишком рано: игрок не успел прочитать.";
      } else {
        log.textContent =
          "Удар через " + delta + " мс. Окно ≥ " + need + " мс — сигнал честный.";
      }
    });
  }

  function initShelfSlider() {
    const track = document.querySelector("[data-shelf-slider]");
    if (!track) return;
    const prev = document.querySelector("[data-shelf-prev]");
    const next = document.querySelector("[data-shelf-next]");
    const step = () => Math.min(track.clientWidth * 0.8, 320);
    if (prev) prev.onclick = () => track.scrollBy({ left: -step(), behavior: "smooth" });
    if (next) next.onclick = () => track.scrollBy({ left: step(), behavior: "smooth" });
  }

  document.addEventListener("DOMContentLoaded", () => {
    if (!document.getElementById("compare-tray")) {
      const tray = document.createElement("div");
      tray.id = "compare-tray";
      tray.className = "compare-tray";
      tray.hidden = true;
      document.body.appendChild(tray);
    }
    bindCompareButtons();
    renderCompare();
    initSignalLab();
    initShelfSlider();
  });
})();
