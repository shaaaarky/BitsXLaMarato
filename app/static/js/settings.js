// Settings: the switches save as soon as they change, so their Save button isn't needed.
// Without JavaScript the button stays and saves as usual.

for (const autosaveForm of document.querySelectorAll("[data-autosave]")) {
  autosaveForm.querySelector("[data-autosave-button]").hidden = true;
  autosaveForm.addEventListener("change", () => autosaveForm.requestSubmit());
}
