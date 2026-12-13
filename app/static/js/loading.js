// Loading screen: forms with data-loading="Text…" cover the page with a spinner and that
// text while the next page loads (creating the account, working out the forecast with
// the weather…), and can't be sent twice in the meantime.

const loadingScreen = document.querySelector("[data-loading-screen]");

// On the document, so it runs after the form's own checks (signup.js) and can see
// if they stopped the form from being sent
document.addEventListener("submit", (event) => {
  const sentForm = event.target;
  if (!loadingScreen || !sentForm.dataset.loading || event.defaultPrevented) return;
  if (sentForm.dataset.sending) {
    event.preventDefault(); // already on its way
    return;
  }
  sentForm.dataset.sending = "1";
  loadingScreen.hidden = false;
  // Set after showing it, so screen readers announce the text
  requestAnimationFrame(() => {
    loadingScreen.querySelector("[data-loading-text]").textContent = sentForm.dataset.loading;
  });
});

// Coming back with the browser's Back button can show the page as it was left: hide it again
window.addEventListener("pageshow", (event) => {
  if (!event.persisted || !loadingScreen) return;
  loadingScreen.hidden = true;
  for (const sentForm of document.querySelectorAll("[data-sending]")) delete sentForm.dataset.sending;
});
