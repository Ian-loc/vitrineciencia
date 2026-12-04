(() => {
  "use strict";

  const buttons = [...document.querySelectorAll("[data-solution-filter]")];
  const cards = [...document.querySelectorAll("[data-solution-card]")];
  const status = document.getElementById("solution-filter-status");
  if (!buttons.length || !cards.length) return;

  const apply = value => {
    let visible = 0;
    cards.forEach(card => {
      const tags = card.dataset.challenges.split(/\s+/);
      const show = value === "all" || tags.includes(value);
      card.hidden = !show;
      if (show) visible += 1;
    });
    buttons.forEach(button => {
      button.setAttribute("aria-pressed", String(button.dataset.solutionFilter === value));
    });
    if (status) {
      status.textContent = visible + (visible === 1 ? " experiência exibida." : " experiências exibidas.");
    }
  };

  buttons.forEach(button => button.addEventListener("click", () => apply(button.dataset.solutionFilter)));
  const requested = new URLSearchParams(location.search).get("desafio");
  apply(buttons.some(button => button.dataset.solutionFilter === requested) ? requested : "all");
})();
