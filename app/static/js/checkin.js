// Daily check-in page: one question at a time with Back / Next, and the word above each
// slider ("Bé", "Bastant"...) follows it as it moves. Without JavaScript the page still
// works: all the questions show one under the other with a single Save button.

const form = document.querySelector("[data-stepper]");

if (form) {
  const steps = [...form.querySelectorAll("[data-step]")];
  const backButton = form.querySelector("[data-back]");
  const nextButton = form.querySelector("[data-next]");
  const saveButton = form.querySelector("[data-submit]");
  const count = form.querySelector("[data-count]");
  const progressFill = form.querySelector("[data-progress-fill]");
  let current = 0;

  function show(index, moveFocus) {
    current = index;
    steps.forEach((step, i) => { step.hidden = i !== index; });
    backButton.hidden = index === 0;
    nextButton.hidden = index === steps.length - 1;
    saveButton.hidden = index !== steps.length - 1;
    count.textContent = form.dataset.stepText.replace("{n}", index + 1);
    progressFill.style.width = `${((index + 1) / steps.length) * 100}%`;
    if (moveFocus) steps[index].querySelector(".slider").focus();
  }

  for (const step of steps) {
    const slider = step.querySelector(".slider");
    const word = step.querySelector("[data-word]");
    const number = step.querySelector("[data-number]");
    const words = JSON.parse(step.dataset.words);

    function update() {
      const value = Number(slider.value);
      const label = words[Math.min(4, Math.floor((value - 1) / 20))];
      word.textContent = label;
      number.textContent = value;
      slider.setAttribute("aria-valuetext", `${value}, ${label}`);
      slider.style.setProperty("--fill", `${((value - 1) / 99) * 100}%`);
    }

    slider.addEventListener("input", update);
    slider.addEventListener("keydown", (event) => {
      if (event.key !== "Enter") return;
      event.preventDefault();
      if (current < steps.length - 1) show(current + 1, true);
      else form.requestSubmit();
    });
  }

  backButton.addEventListener("click", () => show(current - 1, true));
  nextButton.addEventListener("click", () => show(current + 1, true));

  // After a failed save, start on the first question with a problem
  const firstError = steps.findIndex((step) => step.querySelector(".field-error"));
  form.classList.add("is-stepping");
  form.querySelector("[data-progress]").hidden = false;
  show(firstError > -1 ? firstError : 0, false);
}
