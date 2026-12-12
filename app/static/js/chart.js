// History chart on the home page: shows a vertical line and that day's values under
// the pointer, or with the arrow keys when the chart has focus. Everything it shows
// is also in the table under the chart, so the chart works without JavaScript too.

for (const chart of document.querySelectorAll("[data-chart]")) {
  const plot = chart.querySelector(".chart-plot");
  const crosshair = plot.querySelector(".chart-crosshair");
  const tooltip = plot.querySelector(".chart-tooltip");
  const days = JSON.parse(chart.querySelector("[data-chart-days]").textContent);
  const series = [
    { key: "felt", label: chart.dataset.labelFelt, dot: plot.querySelector('[data-hover="felt"]') },
    { key: "predicted", label: chart.dataset.labelPredicted, dot: plot.querySelector('[data-hover="predicted"]') },
  ];
  let current = null;

  function leftPercent(index) {
    return days.length > 1 ? (index / (days.length - 1)) * 100 : 50;
  }

  function show(index) {
    current = index;
    const day = days[index];
    const left = leftPercent(index);

    crosshair.style.left = `${left}%`;
    crosshair.hidden = false;

    // Rebuild the readout with textContent (never innerHTML)
    tooltip.replaceChildren();
    const date = document.createElement("p");
    date.className = "chart-tooltip-date";
    date.textContent = day.date;
    tooltip.append(date);

    for (const { key, label, dot } of series) {
      const value = day[key];
      dot.hidden = value === null;
      if (value !== null) {
        dot.style.left = `${left}%`;
        dot.style.top = `${day[key + "_top"]}%`;
      }
      const row = document.createElement("p");
      row.className = "chart-tooltip-row";
      const lineKey = document.createElement("span");
      lineKey.className = `legend-key legend-${key}`;
      const strong = document.createElement("strong");
      strong.textContent = value ?? "—";
      const name = document.createElement("span");
      name.textContent = label;
      row.append(lineKey, strong, name);
      tooltip.append(row);
    }

    // Keep the readout inside the chart: right of the line, or left near the edge
    tooltip.hidden = false;
    tooltip.classList.toggle("flip", left > 60);
    tooltip.style.left = `${left}%`;
  }

  function hide() {
    current = null;
    crosshair.hidden = true;
    tooltip.hidden = true;
    for (const { dot } of series) dot.hidden = true;
  }

  plot.addEventListener("pointermove", (event) => {
    const box = plot.getBoundingClientRect();
    const ratio = Math.min(1, Math.max(0, (event.clientX - box.left) / box.width));
    show(Math.round(ratio * (days.length - 1)));
  });
  plot.addEventListener("pointerleave", () => {
    if (document.activeElement !== plot) hide();
  });

  plot.addEventListener("focus", () => show(current ?? days.length - 1));
  plot.addEventListener("blur", hide);
  plot.addEventListener("keydown", (event) => {
    const moves = { ArrowLeft: -1, ArrowRight: 1, Home: -Infinity, End: Infinity };
    if (event.key === "Escape") return hide();
    if (!(event.key in moves)) return;
    event.preventDefault();
    const next = (current ?? days.length - 1) + moves[event.key];
    show(Math.min(days.length - 1, Math.max(0, next)));
  });
}
