// Create account: three steps (name, the other details, email and password), one at a time.
// Each step is checked before moving on, with the same rules as the server and its messages
// in the page's language (data-msg-* on each field), so the account is only made once
// everything is filled in. Without JavaScript the three steps show one under the other
// and the server checks everything.

const signupForm = document.querySelector("[data-signup]");

if (signupForm) {
  const steps = [...signupForm.querySelectorAll("[data-step]")];
  const backLink = document.querySelector("[data-signup-back]");
  const nextButton = signupForm.querySelector("[data-next]");
  const createButton = signupForm.querySelector("[data-submit]");
  const count = document.querySelector("[data-count]");
  const progressFill = document.querySelector("[data-progress-fill]");
  let current = 0;

  function fieldsOf(step) {
    return [...step.querySelectorAll("input, select")];
  }

  function show(index, moveFocus) {
    current = index;
    steps.forEach((step, i) => { step.hidden = i !== index; });
    nextButton.hidden = index === steps.length - 1;
    createButton.hidden = index !== steps.length - 1;
    count.textContent = signupForm.dataset.stepText.replace("{n}", index + 1);
    progressFill.style.width = `${((index + 1) / steps.length) * 100}%`;
    if (moveFocus) fieldsOf(steps[index])[0].focus();
  }

  // What's wrong with a field (the message to show), or null if it's fine
  function problem(field) {
    const validity = field.validity;
    const messages = field.dataset;
    if (validity.valueMissing) return messages.msgMissing;
    if (validity.rangeOverflow) return messages.msgOverflow || messages.msgInvalid;
    if (validity.rangeUnderflow) return messages.msgUnderflow || messages.msgInvalid;
    if (!validity.valid) return messages.msgInvalid;
    if (field.dataset.check === "phone") {
      // Same as the server: spaces, dots, dashes, brackets and +34 don't count
      const phone = field.value.replace(/[\s().-]/g, "").replace(/^(\+34|0034)/, "");
      if (!/^[6789]\d{8}$/.test(phone)) return messages.msgInvalid;
    }
    return null;
  }

  // Shows (or clears) the message under a field, the same way the server does
  function mark(field, message) {
    const id = `${field.id}-error`;
    let error = document.getElementById(id);
    const described = (field.getAttribute("aria-describedby") || "").split(" ").filter((x) => x && x !== id);
    if (message) {
      if (!error) {
        error = document.createElement("p");
        error.className = "field-error";
        error.id = id;
        field.closest(".field").append(error);
      }
      error.textContent = message;
      field.setAttribute("aria-invalid", "true");
      described.push(id);
    } else {
      error?.remove();
      field.removeAttribute("aria-invalid");
    }
    if (described.length) field.setAttribute("aria-describedby", described.join(" "));
    else field.removeAttribute("aria-describedby");
  }

  // Marks every field of a step; returns true if they're all fine
  function check(index) {
    let firstWrong = null;
    for (const field of fieldsOf(steps[index])) {
      const message = problem(field);
      mark(field, message);
      if (message && !firstWrong) firstWrong = field;
    }
    firstWrong?.focus();
    return !firstWrong;
  }

  nextButton.addEventListener("click", () => {
    if (check(current)) show(current + 1, true);
  });

  // The "Back" box: on the first step it leaves (it's a link to the start page)
  backLink.addEventListener("click", (event) => {
    if (current === 0) return;
    event.preventDefault();
    show(current - 1, true);
  });

  // Enter goes to the next step instead of sending the form half filled in
  signupForm.addEventListener("keydown", (event) => {
    if (event.key !== "Enter" || current === steps.length - 1) return;
    if (["BUTTON", "SELECT"].includes(event.target.tagName)) return;
    event.preventDefault();
    nextButton.click();
  });

  // Once a field is marked wrong, the message goes away as soon as it's fixed
  signupForm.addEventListener("input", (event) => {
    if (event.target.getAttribute("aria-invalid")) mark(event.target, problem(event.target));
  });
  signupForm.addEventListener("change", (event) => {
    if (event.target.getAttribute("aria-invalid")) mark(event.target, problem(event.target));
  });

  // Last check before creating the account: go to the first step with a problem
  signupForm.addEventListener("submit", (event) => {
    const wrong = steps.findIndex((step) => fieldsOf(step).some(problem));
    if (wrong === -1) return;
    event.preventDefault();
    show(wrong, false);
    check(wrong);
  });

  // After the server found a problem, start on the first step with one
  const firstError = steps.findIndex((step) => step.querySelector(".field-error"));
  signupForm.classList.add("is-stepping");
  document.querySelector("[data-progress]").hidden = false;
  show(firstError > -1 ? firstError : 0, false);
}
