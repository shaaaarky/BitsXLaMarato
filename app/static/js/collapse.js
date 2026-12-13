// Home page: an arrow on the left of each section title (sections with data-collapsible)
// folds the section away, and it stays that way next time (remembered in this browser).
// On phones every section starts folded, as a box you tap to open; the box shows the
// section's key number (data-summary). Without JavaScript the sections are always open.

const onPhone = window.matchMedia("(max-width: 35.99rem)").matches;

for (const foldable of document.querySelectorAll("[data-collapsible]")) {
  const heading = foldable.querySelector("h2");
  const content = foldable.querySelector(".panel");
  const key = `folded:${foldable.dataset.collapsible}`;
  content.id ||= `${foldable.dataset.collapsible}-content`;

  // The title itself becomes the button, so screen readers read "Tomorrow, button, expanded"
  const button = document.createElement("button");
  button.type = "button";
  button.className = "fold-button";
  button.setAttribute("aria-controls", content.id);
  button.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" '
    + 'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
  button.append(...heading.childNodes);
  if (foldable.dataset.summary) {
    const summary = document.createElement("span");
    summary.className = "fold-summary";
    summary.textContent = foldable.dataset.summary;
    button.append(summary);
  }
  heading.append(button);

  function setOpen(open) {
    content.hidden = !open;
    button.setAttribute("aria-expanded", String(open));
    foldable.classList.toggle("is-folded", !open);
  }

  button.addEventListener("click", () => {
    const open = content.hidden;
    setOpen(open);
    try {
      localStorage.setItem(key, open ? "0" : "1");
    } catch {
      // private window or storage blocked: it just won't be remembered
    }
  });

  // "1" folded, "0" open; nothing saved yet: folded on phones, open on bigger screens
  let saved = null;
  try {
    saved = localStorage.getItem(key);
  } catch {
    // same as above
  }
  setOpen(saved === null ? !onPhone : saved === "0");
}
