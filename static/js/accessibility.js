"use strict";

const readingControls = document.querySelector(".accessibility-controls");
const accessibilityTools = document.querySelector(".accessibility-tools");
const textSize = document.getElementById("text-size");
const readingTheme = document.getElementById("reading-theme");
const resetReading = document.getElementById("reset-reading");
const root = document.documentElement;
const readingStorageKey = "cultura-esg-preferencias-de-leitura";

function hasOption(select, value) {
    return Array.from(select.options).some((option) => option.value === value);
}

function applyReadingPreferences(preferences) {
    const size = hasOption(textSize, preferences.size) ? preferences.size : "100";
    const theme = hasOption(readingTheme, preferences.theme) ? preferences.theme : "default";

    textSize.value = size;
    readingTheme.value = theme;
    root.style.setProperty("--reading-scale", Number(size) / 100);
    root.toggleAttribute("data-large-text", size !== "100");
    if (theme === "default") {
        root.removeAttribute("data-reading-theme");
    } else {
        root.dataset.readingTheme = theme;
    }
}

function saveReadingPreferences(preferences) {
    applyReadingPreferences(preferences);
    try {
        if (preferences.size === "100" && preferences.theme === "default") {
            localStorage.removeItem(readingStorageKey);
        } else {
            localStorage.setItem(readingStorageKey, JSON.stringify(preferences));
        }
    } catch {
        // The controls still work when browser storage is unavailable.
    }
}

if (readingControls) {
    let preferences = {};
    try {
        preferences = JSON.parse(localStorage.getItem(readingStorageKey)) || {};
    } catch {
        // Invalid or unavailable storage uses the default options.
    }
    applyReadingPreferences(preferences);
    readingControls.hidden = false;

    readingControls.addEventListener("change", () => {
        saveReadingPreferences({ size: textSize.value, theme: readingTheme.value });
    });
    resetReading.addEventListener("click", () => {
        saveReadingPreferences({ size: "100", theme: "default" });
        textSize.focus();
    });
}

function openAccessibilityTools() {
    if (location.hash === "#recursos-de-acessibilidade") {
        accessibilityTools.open = true;
        accessibilityTools.querySelector("summary").focus();
    }
}

if (accessibilityTools) {
    window.addEventListener("hashchange", openAccessibilityTools);
    openAccessibilityTools();
}

const librasToggle = document.getElementById("activate-libras");
const librasStatus = document.getElementById("libras-status");

if (librasToggle) {
    let librasLoaded = false;
    librasToggle.hidden = false;

    librasToggle.addEventListener("click", () => {
        if (librasToggle.getAttribute("aria-busy") === "true") return;
        if (librasLoaded) {
            const widgetButton = window.VLibrasWidget?.initBtn;
            if (widgetButton) {
                widgetButton.focus();
                widgetButton.click();
            }
            librasStatus.textContent = "Use o botão flutuante do VLibras para selecionar o texto e iniciar a tradução.";
            return;
        }

        const script = document.createElement("script");
        script.src = "https://vlibras.gov.br/app/vlibras-plugin.js";
        librasToggle.setAttribute("aria-busy", "true");
        librasStatus.textContent = "Carregando o VLibras.";
        script.addEventListener("load", () => {
            librasLoaded = true;
            librasToggle.removeAttribute("aria-busy");
            librasToggle.textContent = "Abrir Libras";
            librasStatus.textContent = "O VLibras foi carregado. Use o botão flutuante para abrir o tradutor.";
        }, { once: true });
        script.addEventListener("error", () => {
            script.remove();
            librasToggle.removeAttribute("aria-busy");
            librasStatus.textContent = "O VLibras está indisponível no momento. Tente ativar novamente.";
        }, { once: true });
        document.body.append(script);
    });
}

document.getElementById("form-errors")?.focus();
