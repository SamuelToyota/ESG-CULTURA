"use strict";

const toggle = document.querySelector(".menu-toggle");
const navigation = document.querySelector(".main-nav");
const solutions = document.querySelector(".nav-dropdown");

if (toggle && navigation && solutions) {
    const compact = window.matchMedia("(max-width: 800px)");

    function setMenu(open) {
        navigation.hidden = compact.matches && !open;
        toggle.setAttribute("aria-expanded", String(open));
        toggle.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
        if (!open) solutions.open = false;
    }

    toggle.hidden = false;
    setMenu(false);
    compact.addEventListener("change", () => setMenu(false));
    toggle.addEventListener("click", () => setMenu(navigation.hidden));

    document.addEventListener("click", (event) => {
        if (!solutions.contains(event.target)) solutions.open = false;
    });

    document.addEventListener("keydown", (event) => {
        if (event.key !== "Escape") return;
        if (solutions.open) {
            solutions.open = false;
            solutions.querySelector("summary").focus();
        } else if (compact.matches && !navigation.hidden) {
            setMenu(false);
            toggle.focus();
        }
    });
}

