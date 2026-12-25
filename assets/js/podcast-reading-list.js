(() => {
  "use strict";
  const root = document.getElementById("podcast-reading-list");
  if (!root) return;
  const rows = Array.from(root.querySelectorAll("[data-podcast-key]"));
  const filter = root.querySelector("#podcast-queue-filter");
  const summary = root.querySelector("#podcast-queue-summary");
  const controls = root.querySelector("#podcast-queue-controls");
  const storageKey = "dkharlanau-podcast-reading-progress-v1";
  const statuses = new Set(["ready", "read", "recorded"]);
  function load() {
    try {
      const value = JSON.parse(localStorage.getItem(storageKey) || "{}");
      if (value && typeof value === "object" && !Array.isArray(value)) return value;
    } catch (_) {}
    return {};
  }
  const progress = load();
  let persisted = true;
  function save() {
    try { localStorage.setItem(storageKey, JSON.stringify(progress)); }
    catch (_) { persisted = false; }
  }
  function refresh() {
    let read = 0, recorded = 0;
    for (const row of rows) {
      const select = row.querySelector("[data-podcast-status]");
      const value = select.value;
      if (value === "read") read++;
      if (value === "recorded") recorded++;
      row.hidden = filter.checked && value === "recorded";
    }
    summary.textContent = `${rows.length} texts · ${rows.length - recorded} to record · ${read} read aloud · ${recorded} recorded` +
      (persisted ? "" : " · Browser storage unavailable; progress is temporary.");
  }
  for (const row of rows) {
    const key = row.dataset.podcastKey;
    const select = row.querySelector("[data-podcast-status]");
    const value = progress[key];
    select.value = statuses.has(value) ? value : "ready";
    row.querySelector("[data-podcast-progress]").hidden = false;
    select.addEventListener("change", () => {
      if (!statuses.has(select.value)) return;
      progress[key] = select.value;
      save();
      refresh();
    });
  }
  filter.addEventListener("change", refresh);
  controls.hidden = false;
  refresh();
})();
