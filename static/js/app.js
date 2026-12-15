document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("form[data-confirm]").forEach(form => {
    form.addEventListener("submit", event => {
      if (!window.confirm(form.dataset.confirm)) event.preventDefault();
    });
  });
  document.querySelectorAll("input, select").forEach(field => {
    field.addEventListener("focus", () => field.closest("p")?.classList.add("focused"));
    field.addEventListener("blur", () => field.closest("p")?.classList.remove("focused"));
  });
});
