/*
 * Adwaita for Home Assistant: the parts a theme file cannot reach.
 *  - registers Adwaita Sans and Mono from this folder
 *  - gives each theme its own accent until one is picked under
 *    profile > Theme > Custom colors
 *  - styles a few components from the inside (sliders, the thermostat dial,
 *    segmented buttons, the quick toggles' press area, the settings list)
 *  - draws GNOME's symbolic icons in place of the Material ones it has a match for
 * Everything but the fonts is off unless the selected theme sets `adwaita-theme`.
 */
const base = new URL(".", import.meta.url).href;
const face = (family, file, weight, style = "normal") =>
  `@font-face{font-family:"${family}";src:url("${base}${file}") format("truetype");font-weight:${weight};font-style:${style};font-display:swap}`;
const fonts = document.createElement("style");
fonts.textContent =
  face("Adwaita Sans", "AdwaitaSans-Regular.ttf", "100 900") +
  face("Adwaita Sans", "AdwaitaSans-Italic.ttf", "100 900", "italic") +
  face("Adwaita Mono", "AdwaitaMono-Regular.ttf", "400") +
  face("Adwaita Mono", "AdwaitaMono-Bold.ttf", "700") +
  "html body{font-family:var(--ha-font-family-body, Roboto, Noto, sans-serif)}";
document.head.append(fonts);

const ROUND = `:host { --ha-picture-border-radius: 50%; }`;
const HEADER = (where) => `${where} { --mdc-icon-size: var(--adw-header-icon, 24px); }`;
const STYLES = {
  // AdwScale: a 6 px trough with a 24 x 18 px knob (the big upright sliders stay)
  "ha-control-slider": `
    :host(:not([vertical])) .slider { overflow: visible; }
    :host(:not([vertical])) .slider:not(:has(.slider-track-cursor)) .slider-track-background {
      top: calc(50% - 3px); height: 6px; border-radius: 3px; opacity: 1;
      background: color-mix(in srgb, var(--primary-text-color) 15%, transparent);
    }
    :host(:not([vertical])) .slider .slider-track-bar {
      top: calc(50% - 3px); height: 6px; border-radius: 3px; transform: none;
      width: calc(12px + var(--value, 0) * (100% - 24px));
      transition: width 180ms ease-in-out;
    }
    :host(:not([vertical])) .pressed .slider .slider-track-bar { transition: none; }
    :host(:not([vertical])) .slider .slider-track-bar::after {
      top: -6px; bottom: auto; right: -12px; margin: 0;
      width: 24px; height: 18px; border-radius: 9px; background-color: var(--adw-knob);
      box-shadow: 0 0 0 1px rgba(0,0,6,.1), 0 2px 4px rgba(0,0,6,.2);
    }`,
  // AdwToggleGroup
  "ha-control-select": `
    :host(:not([vertical])) .container { padding: 3px; }
    :host(:not([vertical])) .container::before { background: var(--primary-text-color); opacity: .1; border-radius: 9px; }
    :host(:not([vertical])) .option, :host(:not([vertical])) .option::before { border-radius: 6px; }
    :host(:not([vertical])) .option { font-weight: 700; }
    :host(:not([vertical])) .option::before { background-color: var(--primary-text-color); }
    :host(:not([vertical])) .container:not(:has(.option:nth-of-type(5))) .option[aria-label]::after {
      content: attr(aria-label); display: var(--adw-option-name, none); position: relative; pointer-events: none;
      max-width: 100%; padding: 0 6px; box-sizing: border-box; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
    }
    :host(:not([vertical])) .container:not(:has(.option:nth-of-type(5))) .option[aria-label] .content { display: var(--adw-option-icon, flex); }
    :host(:not([vertical])) .option:hover::before { opacity: .07; }
    :host(:not([vertical])) .option.selected { color: var(--adw-toggle-fg); }
    :host(:not([vertical])) .option.selected::before {
      opacity: 1; background-color: var(--adw-toggle-bg);
      box-shadow: 0 1px 3px 1px rgba(0,0,6,.07), 0 2px 6px 2px rgba(0,0,6,.03);
    }`,
  // the thermostat names its modes, as long as there is room for them
  "hui-climate-hvac-modes-card-feature": `:host { --adw-option-name: block; --adw-option-icon: none; }`,
  // the dial: one solid arc on a grey track, with a white knob
  "ha-control-circular-slider": `
    .background { stroke: var(--primary-text-color); opacity: .15; stroke-width: 18px; }
    .arc { stroke-width: 18px; }
    .arc-active:focus-visible { stroke-width: 22px; }
    .arc-colored { opacity: 1; }
    .arc-clear, .arc-current, .current { opacity: 0; }
    .target-border { stroke: rgba(0,0,6,.15); stroke-width: 34px; }
    .target { stroke-width: 32px; }`,
  "ha-state-control-climate-temperature": "DIAL",
  "ha-state-control-water_heater-temperature": "DIAL",
  "ha-state-control-humidifier-humidity": "DIAL",
  "ha-big-number": `
    .value { font-weight: 800; }
    .value .decimal { font-size: 1em; line-height: inherit; min-height: 0; }
    .displayed-value { align-items: flex-start; }
    .addon:not(.bottom) { flex-direction: row; padding: 0; }
    .value .unit { font-size: .4em; line-height: 1.6; font-weight: 700; margin-inline-start: 2px; }`,
  "ha-control-button": `
    .button:not(:disabled)::before { background-color: var(--primary-text-color); opacity: .1; }
    .button:not(:disabled):hover::before { opacity: .15; }`,
  // tiles: every icon sits on a circle, also those that cannot be pressed
  "ha-tile-icon": `
    .container:not(.background):not(:has(img))::before {
      content: ""; position: absolute; inset: 0; border-radius: inherit;
      background-color: var(--tile-icon-color); opacity: var(--tile-icon-opacity);
    }
    /* quick toggles: the icon's press area covers the pill up to the arrow */
    .container { position: var(--quick-position, relative); }
    .container::before { pointer-events: none; }
    .container[role="button"]::after {
      content: var(--quick-content, none); position: absolute;
      inset: 0 var(--quick-more, 0px) 0 0; border-radius: 24px; cursor: pointer;
    }`,
  // people are round
  "ha-user-badge": ROUND,
  "ha-person-badge": ROUND,
  "ha-entity-marker": ROUND,
  "ha-badge": ROUND,
  // headers: with GNOME's icons on, 20 px boxes give their own 16 px symbols
  "hui-root": HEADER(".toolbar"),
  "ha-top-app-bar-fixed": HEADER(".row"),
  "hass-subpage": HEADER(".toolbar"),
  "hass-tabs-subpage": HEADER(".toolbar"),
  "ha-dialog-header": HEADER(".header-navigation-icon, .header-action-items"),
  "hui-thermostat-card": HEADER(".more-info"),
  // settings: plain symbols in a boxed list
  "ha-config-navigation-list": `
    ha-list-item-button { border-bottom: 1px solid var(--adw-row-line); }
    ha-list-item-button:last-of-type { border-bottom: 0; }
    ha-svg-icon, .icon-background { background: none !important; color: var(--primary-text-color); padding: 0 6px; }
    ha-icon-next { --mdc-icon-size: 18px; }`,
};

// the dials' text and buttons
const DIAL = `
  ha-control-circular-slider::after { display: none; }
  .label, .info .label.secondary { color: var(--secondary-text-color); font-size: var(--ha-font-size-m); font-weight: 400; min-height: 0; }
  .container .info { gap: 0; margin-top: -12px; }
  .container.md ha-big-number { font-size: 44px; }
  .container.md .buttons { display: flex; }
  .container.md ha-control-circular-slider { margin-bottom: 0; }
  .container .dual { gap: 6px; }
  .container .dual ha-big-number { font-size: 30px; }
  .buttons { gap: 12px; bottom: 0; }
  .buttons ha-outlined-icon-button {
    --ha-icon-button-size: 34px; --mdc-icon-size: 18px; --ha-outlined-icon-button-outline-color: transparent !important;
    color: var(--primary-text-color); border-radius: 50%;
    background: color-mix(in srgb, var(--primary-text-color) 10%, transparent);
  }`;

/*
 * The accent. Themes leave primary-color and accent-color alone, so Home
 * Assistant's own picker stays usable; what it picks is set on <html> itself
 * and wins over these rules.
 * (There, primary-color follows ha-color-primary-40, so that is what is set.)
 */
const accent = new CSSStyleSheet();
document.adoptedStyleSheets = [...document.adoptedStyleSheets, accent];
let shown = "";
const applyAccent = (on, color) => {
  const key = on ? color : "";
  if (key === shown) return;
  shown = key;
  const rgb = /^#[0-9a-f]{6}$/i.test(color) ? [1, 3, 5].map((i) => parseInt(color.slice(i, i + 2), 16)).join(", ") : "";
  const ramp = ["05", 10, 20, 30, 40, 50, 60, 70, 80, 90, 95]
    .map((n) => `--ha-color-primary-${n}: ${n === 40 ? "var(--adw-accent)" : `oklch(from var(--adw-accent) ${Number(n) / 100} c h)`};`)
    .join("");
  accent.replaceSync(
    on
      ? `html:root{--primary-color:var(--ha-color-primary-40);--text-primary-color:var(--adw-accent-fg);` +
          `--accent-color:var(--primary-color);--text-accent-color:var(--text-primary-color);` +
          `--light-primary-color:color-mix(in srgb,var(--primary-color) 40%,#fff);--dark-primary-color:color-mix(in srgb,var(--primary-color) 80%,#000);` +
          `${rgb && `--rgb-primary-color:${rgb};--rgb-accent-color:${rgb};`}${ramp}}`
      : ""
  );
};

let on = false;
const sheets = new Map();
const patched = new WeakSet();
const everyElement = function* (node) {
  for (const el of node.querySelectorAll("*")) {
    yield el;
    if (el.shadowRoot) yield* everyElement(el.shadowRoot);
  }
};
// This file can arrive after the page is drawn: catch up with what is there.
let queued = false;
const catchUp = () => {
  if (queued) return;
  queued = true;
  setTimeout(() => {
    queued = false;
    for (const el of everyElement(document)) {
      const sheet = sheets.get(el.localName);
      const dom = el.shadowRoot;
      if (sheet && dom && !dom.adoptedStyleSheets.includes(sheet)) dom.adoptedStyleSheets = [...dom.adoptedStyleSheets, sheet];
      if (on && el.localName === "hui-tile-card" && el._config && !patched.has(el)) el.setConfig(el.parentElement?.config ?? el._config);
    }
  });
};
for (const [tag, css] of Object.entries(STYLES)) {
  const sheet = new CSSStyleSheet();
  sheet.replaceSync(css === "DIAL" ? DIAL : css);
  sheet.disabled = true;
  sheets.set(tag, sheet);
  customElements.whenDefined(tag).then((cls) => {
    if (Array.isArray(cls.elementStyles)) cls.elementStyles.push(sheet);
    catchUp();
  });
}

/*
 * Quick toggles also toggle what Home Assistant's tiles leave to the dialog:
 * media players, thermostats and covers. Not locks, alarms, garage doors, doors
 * or gates: those should not open from a stray press.
 */
const togglesQuickly = (entityId) => {
  const state = document.querySelector("home-assistant")?.hass?.states[entityId];
  const { supported_features: can = 0, device_class: kind } = state?.attributes ?? {};
  switch (entityId.split(".")[0]) {
    case "media_player":
    case "climate":
      return (can & 384) === 384; // can be turned on and off
    case "cover":
      return (can & 3) === 3 && !["garage", "door", "gate"].includes(kind); // can be opened and closed
    default:
      return false;
  }
};
customElements.whenDefined("hui-tile-card").then((cls) => {
  const setConfig = cls.prototype.setConfig;
  cls.prototype.setConfig = function (config) {
    patched.add(this);
    const quick = on && /(^|\s)quick(\s|$)/.test(config?.card_mod?.class ?? "");
    const add = quick && config.entity && !config.icon_tap_action && togglesQuickly(config.entity);
    return setConfig.call(this, add ? { ...config, icon_tap_action: { action: "toggle" } } : config);
  };
  catchUp();
});

/*
 * Icons. Every icon ends up in ha-svg-icon as a Material drawing; that drawing is
 * the key to GNOME's. Theirs fill a 16 px frame, so they get the margin Material
 * icons have built in.
 */
let icons;
let iconsOn = false;
const swapped = (el) => iconsOn && icons && !el.viewBox && !el.secondaryPath && icons.get(el.path);
customElements.whenDefined("ha-svg-icon").then((cls) => {
  const render = cls.prototype.render;
  cls.prototype.render = function () {
    const icon = swapped(this);
    if (!icon) return render.call(this);
    const [path, secondaryPath] = [icon].flat();
    return render.call({ path, secondaryPath, viewBox: "-2 -2 20 20" });
  };
});
const applyIcons = async (wanted) => {
  if (wanted === iconsOn) return;
  iconsOn = wanted;
  if (wanted && !icons) icons = (await import(`${base}icons.js`)).default;
  for (const el of everyElement(document)) if (el.localName === "ha-svg-icon") el.requestUpdate?.();
};

const root = document.documentElement;
const update = () => {
  const style = getComputedStyle(root);
  on = style.getPropertyValue("--adwaita-theme").trim() === "1";
  applyAccent(on, style.getPropertyValue("--adw-accent").trim());
  applyIcons(on && style.getPropertyValue("--adwaita-icons").trim() === "1");
  for (const sheet of sheets.values()) sheet.disabled = !on;
};
update();
new MutationObserver(update).observe(root, { attributes: true, attributeFilter: ["style"] });
