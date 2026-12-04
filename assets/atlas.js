(() => {
  "use strict";

  const landscape = document.querySelector("[data-atlas-landscape]");
  if (landscape) {
    const scene = landscape.querySelector(".atlas-scene");
    const features = [...landscape.querySelectorAll("[data-atlas-feature]")];
    const controls = document.createElement("div");
    controls.className = "atlas-controls";
    controls.setAttribute("role", "group");
    controls.setAttribute("aria-label", "Elementos da paisagem");
    features[0].before(controls);

    const selectors = [];
    const select = feature => {
      features.forEach(panel => { panel.hidden = panel !== feature; });
      selectors.forEach(button => {
        button.setAttribute("aria-pressed", String(button.getAttribute("aria-controls") === feature.id));
      });
    };

    features.forEach(feature => {
      const label = feature.querySelector("h3").textContent;
      const choice = document.createElement("button");
      choice.type = "button";
      choice.textContent = label;
      choice.setAttribute("aria-controls", feature.id);
      choice.addEventListener("click", () => select(feature));
      controls.append(choice);

      const point = document.createElement("button");
      point.type = "button";
      point.className = "atlas-hotspot";
      point.textContent = "+";
      point.dataset.feature = feature.id;
      point.title = label;
      point.setAttribute("aria-label", "Localizar " + label.toLocaleLowerCase("pt-BR"));
      point.setAttribute("aria-controls", feature.id);
      point.addEventListener("click", () => select(feature));
      scene.append(point);
      selectors.push(choice, point);
    });

    select(features[0]);
  }

  const mapControls = document.querySelector("[data-atlas-map-controls]");
  if (mapControls) {
    const buttons = [...mapControls.querySelectorAll("button")];
    const maps = [...document.querySelectorAll("[data-atlas-map]")];
    buttons.forEach(button => {
      button.addEventListener("click", () => {
        const choice = button.dataset.mapChoice;
        maps.forEach(map => {
          map.hidden = choice !== "ambos" && map.dataset.atlasMap !== choice;
        });
        buttons.forEach(option => {
          option.setAttribute("aria-pressed", String(option === button));
        });
      });
    });
    mapControls.hidden = false;
  }
})();
