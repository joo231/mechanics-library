
(function () {
  function initSliders() {
    document.querySelectorAll("[data-slider]").forEach((root) => {
      const track = root.querySelector("[data-track]");
      const prev = root.querySelector("[data-prev]");
      const next = root.querySelector("[data-next]");
      if (!track) return;
      const step = () => Math.min(track.clientWidth * 0.85, 340);
      if (prev) prev.onclick = () => track.scrollBy({ left: -step(), behavior: "smooth" });
      if (next) next.onclick = () => track.scrollBy({ left: step(), behavior: "smooth" });
    });
  }
  function initTensionLab() {
    const root = document.getElementById("tension-lab");
    if (!root) return;
    const risk = root.querySelector("#risk");
    const reward = root.querySelector("#reward");
    const out = root.querySelector("[data-out]");
    const paint = () => {
      const r = Number(risk.value);
      const w = Number(reward.value);
      const ratio = (w / Math.max(r, 1)).toFixed(2);
      let verdict = "Скучная витрина: награда слишком дешёвая.";
      if (r >= 6 && w >= 6 && Math.abs(r - w) <= 2) verdict = "Читаемый риск: цена и приз спорят на равных.";
      else if (r > w + 2) verdict = "Страх без приза: игрок уйдёт в безопасный маршрут.";
      else if (w > r + 2) verdict = "Витрина: приз есть, решения нет.";
      out.textContent = "Отношение награда/риск = " + ratio + ". " + verdict;
    };
    risk.addEventListener("input", paint);
    reward.addEventListener("input", paint);
    paint();
  }
  function initSignalBeat() {
    const root = document.getElementById("signal-beat");
    if (!root) return;
    const lag = root.querySelector("#beat-lag");
    const label = root.querySelector("#beat-lag-out");
    const warn = root.querySelector("[data-warn]");
    const hit = root.querySelector("[data-hit]");
    const log = root.querySelector("[data-log]");
    let armed = false;
    let at = 0;
    const sync = () => { label.textContent = lag.value + " мс"; };
    lag.addEventListener("input", sync); sync();
    warn.onclick = () => { armed = true; at = performance.now(); log.textContent = "Намёк дан."; };
    hit.onclick = () => {
      if (!armed) { log.textContent = "Сначала намёк."; return; }
      const d = Math.round(performance.now() - at);
      armed = false;
      log.textContent = d < Number(lag.value)
        ? ("Удар через " + d + " мс — рано, игрок не успел.")
        : ("Удар через " + d + " мс — окно честное.");
    };
  }
  document.addEventListener("DOMContentLoaded", () => {
    initSliders();
    initTensionLab();
    initSignalBeat();
  });
})();
