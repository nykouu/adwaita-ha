/*
 * Adwaita for Home Assistant: the parts a theme file cannot reach.
 *  - registers Adwaita Sans and Mono from this folder
 *  - gives each theme its own accent until one is picked under
 *    profile > Theme > Custom colors
 *  - styles a few components from the inside (sliders, the thermostat dial,
 *    segmented buttons, fields, tabs, headers, the quick toggles' press area)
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
// black or white, whichever reads better on a color
const ON = (color) => `oklab(from ${color} clamp(0, (0.71 - l) * 1000, 1) 0 0)`;
// the big upright controls in a device's details
const UPRIGHT = `
    :host(:not(#a)) :is(ha-control-slider, ha-control-switch, ha-control-select) {
      max-height: 300px; --control-slider-thickness: 120px; --control-switch-thickness: 120px; --control-select-thickness: 120px;
      --control-slider-border-radius: 18px; --control-switch-border-radius: 18px; --control-select-border-radius: 18px;
    }
    :host(:not(#a)) .buttons { width: 120px; max-height: 300px; padding: 0; --control-button-border-radius: 18px; }
    :host(:not(#a)) .buttons ha-control-button { --control-button-border-radius: 18px; }
    :host(:not(#a)) .buttons ha-control-button.active { --control-button-icon-color: ${ON("var(--color)")}; }`;
const GREY_TRACK = `${UPRIGHT}
    :host(:not(#a)) ha-control-slider { --control-slider-background: var(--primary-text-color) !important; --control-slider-background-opacity: .15; }`;
// partly cloudy has a day and a night drawing, so it is told apart here
const WEATHER_ICON = `
    :host(:not(#a)) svg:has(> .cloud-back):is(:has(> .sun), :has(> .moon)) { background: var(--adw-weather, none); mask: var(--adw-weather-day) center / contain no-repeat; }
    :host(:not(#a)) svg:has(> .cloud-back):has(> .moon) { mask-image: var(--adw-weather-night); }
    :host(:not(#a)) svg:has(> .cloud-back):is(:has(> .sun), :has(> .moon)) > * { opacity: var(--adw-weather-stock, 1); }`;
const ROW_FIELD = `:host(:not(#a)) ha-input { flex: 1; width: auto; min-width: 0; }`;
const CARD_TITLE = `:host(:not(#a)) .card-header { font-size: var(--ha-font-size-m); font-weight: 700; letter-spacing: 0; }`;
// a header in three columns, so the title sits in the middle of the bar
const COLUMNS = "display: grid; grid-template-columns: minmax(min-content, 1fr) minmax(0, auto) minmax(min-content, 1fr)";
const TITLE = "font-size: var(--ha-font-size-m); font-weight: 700; text-align: center";
const FOCUS = "outline: 2px solid color-mix(in srgb, var(--primary-color) 50%, transparent); outline-offset: -2px";
const INVALID = "outline: 2px solid color-mix(in srgb, var(--error-color) 60%, transparent); outline-offset: -2px";
const FIELD = `
    :host(:not(#a)[appearance="material"]) wa-input::part(base) { border-radius: var(--adw-field-radius, 9px); }
    :host(:not(#a)[appearance="material"]) wa-input::part(base)::after { display: none; }
    :host(:not(#a)[appearance="material"]) wa-input.no-label::part(base) { height: var(--adw-field-height, 40px); padding: 0 12px; }
    :host(:not(#a):focus-within) wa-input::part(base) { ${FOCUS}; }
    :host(:not(#a)) wa-input.invalid:not([disabled])::part(base) { ${INVALID}; }`;
const APP_BAR = `
    ${HEADER(".row")}
    .top-app-bar { background-color: var(--adw-header-bg); }
    .top-app-bar.scrolled:not(.pane-header) { box-shadow: none; }
    .title { ${TITLE}; }
    .title ::slotted(*) { font-size: inherit !important; font-weight: inherit !important; }
    .top-app-bar:not(.pane-header) .row:not(:has(.center)) { ${COLUMNS}; }
    .top-app-bar:not(.pane-header) .row:not(:has(.center)) #navigation { display: contents; }
    .top-app-bar:not(.pane-header) .row:not(:has(.center)) slot[name="navigationIcon"] { display: flex; grid-column: 1; padding-inline-start: 12px; }
    .top-app-bar:not(.pane-header) .row:not(:has(.center)) .title { grid-column: 2; padding: 0; }
    .top-app-bar:not(.pane-header) .row:not(:has(.center)) #actions { grid-column: 3; }`;
// Everything here outranks Home Assistant's own rules through :host(:not(#a)).
const STYLES = {
  // fields: a rounded box, and a ring instead of a line while in use
  "ha-input": FIELD,
  "ha-input-search": FIELD,
  "hui-text-entity-row": ROW_FIELD,
  "hui-input-text-entity-row": ROW_FIELD,
  // its label clips letters like g and p otherwise
  "ha-panel-todo": `:host(:not(#a)) ha-dropdown ha-button div { line-height: 1.4; }`,
  "ha-textarea": `
    :host(:not(#a)) wa-textarea::part(base) { border-radius: 9px; }
    :host(:not(#a)) wa-textarea::part(base)::after { display: none; }
    :host(:not(#a):is(:focus-within, [focused])) wa-textarea::part(base) { ${FOCUS}; }
    :host(:not(#a)) wa-textarea.invalid:not([disabled])::part(base) { ${INVALID}; }`,
  "ha-picker-field": `
    :host(:not(#a)) .field { border-radius: 9px; }
    :host(:not(#a)) .field::after { display: none; }
    :host(:not(#a)) .field:focus-within { ${FOCUS}; }
    :host(:not(#a)[invalid]) .field { ${INVALID}; }`,
  "ha-base-time-input": `
    :host(:not(#a)) .time-input-wrap { --adw-field-radius: 0; --adw-field-height: 56px; border-radius: 9px; padding-right: 0; }
    :host(:not(#a)) :is(.time-separator, .sign, .sign-divider, ha-icon-button) { border-bottom: 0; }`,
  "system-log-card": CARD_TITLE,
  "error-log-card": CARD_TITLE,
  // tabs: AdwViewSwitcher
  "ha-tab": `
    :host(:not(#a)[active]) { color: inherit; }
    :host(:not(#a):not([narrow])) { display: block; }
    :host(:not(#a):not([narrow])) div { height: 34px; border: 0; border-radius: 9px; overflow: hidden; font-weight: 700; padding: 0 12px; --mdc-icon-size: 20px; transition: background 200ms ease-out; }
    :host(:not(#a):not([narrow])) div::before, :host(:not(#a):not([narrow])) div::after { display: none; }
    :host(:not(#a)[narrow]) div { height: calc(var(--header-height) - 7px); margin: 3px; border-radius: 9px; font-weight: 700; overflow: hidden; }
    :host(:not(#a)[narrow]) { --mdc-icon-size: 20px; line-height: 14px; }
    :host(:not(#a)[narrow]) ::slotted([slot="icon"]) { margin-bottom: 1px !important; }
    :host(:not(#a)[active]) div { background: color-mix(in srgb, currentColor 10%, transparent); }`,
  "ha-tab-group": `
    :host(:not(#a)) { --ha-tab-indicator-color: transparent; --ha-tab-active-text-color: currentColor; --track-width: 0px; }
    :host(:not(#a)) .tab-group-top .tabs { gap: 3px; border: 0; margin-inline: auto; width: max-content; padding-block: 3px; flex: 0 0 auto; }`,
  "ha-tab-group-tab": `
    :host(:not(#a)) { border-radius: 9px; font-weight: 700; opacity: 1; transition: background 200ms ease-out; }
    :host(:not(#a)) .tab { box-sizing: border-box; height: 34px; padding: 0 12px; font-weight: 700; }
    :host(:not(#a):hover:not([disabled])) { background: color-mix(in srgb, currentColor 7%, transparent); }
    :host(:not(#a)[active]) { background: color-mix(in srgb, currentColor 10%, transparent); }`,
  // AdwToggleGroup, as built from buttons
  "ha-button-toggle-group": `
    :host(:not(#a)) wa-button-group::part(base) { gap: 0; padding: 3px; border-radius: 9px; background: color-mix(in srgb, var(--primary-text-color) 10%, transparent); }
    :host(:not(#a)) ha-button { --ha-button-height: 28px; --ha-button-border-radius: 6px; margin: 0; }
    :host(:not(#a)) ha-button::part(base) { border-radius: 6px; border: 0; background-color: transparent; color: var(--primary-text-color); font-weight: 700; }
    :host(:not(#a)) ha-button:hover::part(base) { background-color: color-mix(in srgb, var(--primary-text-color) 7%, transparent); }
    :host(:not(#a)) ha-button[appearance="accent"]::part(base) {
      background-color: var(--adw-toggle-bg); color: var(--adw-toggle-fg);
      box-shadow: 0 1px 3px 1px rgba(0,0,6,.07), 0 2px 6px 2px rgba(0,0,6,.03);
    }`,
  // a device's details
  "ha-more-info-state-header": `
    :host(:not(#a)) .state { font-size: 24px; font-weight: 800; line-height: 32px; font-feature-settings: "tnum"; }
    :host(:not(#a)) .last-changed { font-size: var(--ha-font-size-m); font-weight: 400; letter-spacing: 0; color: var(--secondary-text-color); padding: 0; }`,
  "ha-state-control-light-brightness": GREY_TRACK,
  "ha-state-control-fan-speed": GREY_TRACK,
  "ha-state-control-valve-position": GREY_TRACK,
  "light-color-temp-picker": UPRIGHT,
  "ha-state-control-toggle": UPRIGHT,
  "ha-state-control-lock-toggle": UPRIGHT,
  "ha-state-control-valve-toggle": UPRIGHT,
  "ha-state-control-alarm_control_panel-modes": UPRIGHT,
  "ha-control-switch": `
    :host(:not(#a)[vertical]) .switch .background { background-color: var(--primary-text-color); opacity: .15; }
    :host(:not(#a)[vertical]) .switch .button { color: ${ON("var(--control-switch-off-color)")}; }
    :host(:not(#a)[vertical]) .switch[checked] .button { color: ${ON("var(--control-switch-on-color)")}; }
    :host(:not(#a)[vertical]) .switch:not([disabled]):hover .background { opacity: .2; }`,
  // round buttons side by side; the one in use is darker
  "ha-icon-button-group": `
    :host(:not(#a)) { height: 44px; background: none; border-radius: 0; gap: 12px; }
    :host(:not(#a)) .thumb { top: 0; width: 44px; height: 44px; margin-left: -2px; background-color: color-mix(in srgb, var(--primary-text-color) 22%, transparent); }
    :host(:not(#a)) .thumb.border-only { border-color: var(--primary-color); background: none; }
    :host(:not(#a)) ::slotted(.separator) { display: none; }
    :host(:not(#a)) ::slotted(:is(ha-icon-button, ha-icon-button-toggle)) {
      --ha-icon-button-size: 44px; --mdc-icon-size: 20px; border-radius: 50%;
      background: color-mix(in srgb, var(--primary-text-color) 10%, transparent);
    }`,
  "ha-icon-button-toggle": `
    :host(:not(#a)[selected]) ha-button::part(base) { color: inherit; }`,
  "more-info-light": `
    :host(:not(#a)[adw-on]) ha-icon-button-group > ha-icon-button:first-child { background: var(--primary-color); color: var(--text-primary-color); }
    :host(:not(#a)) ha-more-info-light-favorite-colors { --ha-favorite-color-button-size: 34px; }`,
  "ha-more-info-favorites": `
    :host(:not(#a)) .container { gap: 12px; }
    :host(:not(#a)) ha-control-button.active { --control-button-background-opacity: 1; --control-button-icon-color: ${ON("var(--favorite-item-active-background-color, var(--primary-color))")}; }`,
  "ha-control-select-menu": `:host { --control-select-menu-background-color: var(--primary-text-color); --control-select-menu-background-opacity: .1; }`,
  "ha-more-info-cover-buttons": `
    :host(:not(#a)) ha-control-button { height: 56px; --control-button-border-radius: 12px; }`,
  "ha-state-control-cover": `
    :host(:not(#a)) .control { border-radius: 24px; --cover-drawing-frame: color-mix(in srgb, var(--primary-text-color) 15%, var(--ha-dialog-surface-background)); }`,
  "more-info-lock": `
    :host(:not(#a)) .open-button:not(.confirm) { --control-button-background-color: var(--primary-text-color); }
    :host(:not(#a)) .open-button.confirm { --control-button-background-opacity: .3; }
    :host(:not(#a)) .open-button { height: 40px; --control-button-border-radius: 9px; }
    :host(:not(#a)) .open-done { line-height: 40px; margin: 0; }`,
  "more-info-media_player": `
    :host(:not(#a)) .cover-image { border-radius: 24px; }
    @media (max-height: 750px) { :host(:not(#a)) .cover-image { border-radius: 12px; } }`,
  // the gauge: a thinner arc with round ends, and a knob for a needle
  "ha-gauge": `
    :host(:not(#a)) svg.gauge { overflow: visible; }
    :host(:not(#a)) :is(.levels-base, .level, .value) { stroke-width: 9; }
    :host(:not(#a)) .levels-base { stroke: color-mix(in srgb, var(--primary-text-color) 15%, transparent); stroke-linecap: round; }
    :host(:not(#a)) :is(.value, .levels-base + .level, .level:has(+ .needle)) { stroke-linecap: round !important; }
    :host(:not(#a)) .needle {
      d: path("M-46.5 0a6.5 6.5 0 1 0 13 0a6.5 6.5 0 1 0-13 0z"); fill: var(--adw-knob); stroke: rgba(0,0,6,.2); stroke-width: .5;
    }
    :host(:not(#a)) .value-text { font-weight: 800; }`,
  // weather: GNOME's symbols, see applyWeather
  "hui-weather-forecast-card": `${WEATHER_ICON}
    :host(:not(#a)) .state, :host(:not(#a)) .temp-attribute .temp { font-size: 24px; font-weight: 800; }
    :host(:not(#a)) .temp-attribute .temp span { font-size: 14px; top: 3px; }
    :host(:not(#a)) .forecast .temp { font-size: var(--ha-font-size-m); }`,
  "more-info-weather": `${WEATHER_ICON}
    :host(:not(#a)) .state, :host(:not(#a)) .temp-attribute .temp { font-size: 24px; font-weight: 800; }
    :host(:not(#a)) .temp-attribute .temp span { font-size: 14px; top: 3px; }`,
  "hui-weather-entity-row": WEATHER_ICON,
  // titles inside cards
  "ha-card": `
    :host(:not(#a)) .card-header, :host(:not(#a)) ::slotted(.card-header) { font-size: var(--ha-font-size-m); font-weight: 700; letter-spacing: 0; line-height: 24px; padding: 12px 16px; }`,
  // AdwScale: a 6 px trough with a 24 x 18 px knob (upright: a filled column with a short grip)
  "ha-control-slider": `
    :host(:not(#a)[vertical]) .container { --handle-size: 5px; --handle-margin: 9px; }
    :host(:not(#a)[vertical]) .slider .slider-track-bar { border-radius: 0; }
    :host(:not(#a)[vertical]) .slider .slider-track-bar::after {
      width: 36px; background-color: oklab(from var(--control-slider-color) clamp(0, (0.71 - l) * 1000, 1) 0 0 / .6);
    }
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
    :host(:not(#a)[vertical]) .container { padding: 6px; }
    :host(:not(#a)[vertical]) .option.selected { color: ${ON("var(--control-select-color)")}; }
    :host(:not(#a)[vertical]) .container::before { background: var(--primary-text-color); opacity: .15; }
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
    /* only the defaults: a button with a color of its own keeps it */
    :host { --control-button-background-color: var(--primary-text-color); --control-button-background-opacity: .1; }
    .button::before { z-index: -1; } /* a solid fill must not cover a plain text label */
    .button:not(:disabled):hover::before { opacity: calc(var(--control-button-background-opacity) + .05); }`,
  // tiles: every icon sits on a circle, also those that cannot be pressed
  "ha-tile-icon": `
    .container:not(.background):not(:has(img))::before {
      content: var(--adw-tile-circle, ""); position: absolute; inset: 0; border-radius: inherit;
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
  "ha-top-app-bar-fixed": APP_BAR,
  "ha-two-pane-top-app-bar-fixed": APP_BAR,
  "hass-subpage": `
    ${HEADER(".toolbar")}
    :host(:not(#a)) .toolbar { background-color: var(--adw-header-bg); }
    :host(:not(#a)) .toolbar-content { ${COLUMNS}; padding: 0 12px; }
    :host(:not(#a)) .toolbar-content > :first-child { grid-column: 1; justify-self: start; color: inherit; }
    :host(:not(#a)) .main-title { ${TITLE}; grid-column: 2; margin: 0; display: block; white-space: nowrap; }
    :host(:not(#a)) slot[name="toolbar-icon"] { grid-column: 3; display: flex; align-items: center; justify-content: flex-end; }`,
  "hass-tabs-subpage": `
    ${HEADER(".toolbar")}
    :host(:not(#a)) .toolbar { background-color: var(--adw-header-bg); border-bottom-color: var(--adw-header-line); color: var(--app-header-text-color); }
    :host(:not(#a)) .toolbar-content { ${COLUMNS}; padding: 0 12px; }
    :host(:not(#a)) .toolbar-content > :first-child { grid-column: 1; justify-self: start; margin: 0; color: inherit; }
    :host(:not(#a)) .main-title { ${TITLE}; grid-column: 2; margin: 0; color: inherit; }
    :host(:not(#a)) #toolbar-icon { grid-column: 3; justify-self: end; min-width: 0; }
    :host(:not(#a)) #tabbar:not(.bottom-bar) { grid-column: 2; gap: 3px; align-items: center; }
    :host(:not(#a)) #tabbar > a { color: inherit; border-radius: 9px; }
    :host(:not(#a)) #tabbar:not(.bottom-bar) > a { max-width: none; flex: 0 1 auto; min-width: 0; }
    :host(:not(#a)) #tabbar.bottom-bar { background-color: var(--adw-header-bg); border-top-color: var(--adw-header-line); padding-inline: 3px; }`,
  "ha-dialog-header": `
    ${HEADER(".header-navigation-icon, .header-action-items")}
    :host(:not(#a)) .header-navigation-icon, :host(:not(#a)) .header-action-items { flex: 1 1 0; min-width: min-content; }
    :host(:not(#a)) .header-action-items { justify-content: flex-end; }
    :host(:not(#a)) .header-content { flex: 0 1 auto; text-align: center; }
    :host(:not(#a)) .header-title { ${TITLE}; height: auto; line-height: 20px; }
    :host(:not(#a)) .header-subtitle { font-size: 12px; line-height: 16px; }`,
  // a pop-up's close button: a small circle, with the larger press area it had
  "ha-icon-button": `
    :host([adw-close]:is([slot$="avigationIcon"], [slot$="ctionItems"], [data-dialog="close"])) ha-button::after { inset: calc(50% - 12px); opacity: .1; }
    :host([adw-close]:is([slot$="avigationIcon"], [slot$="ctionItems"], [data-dialog="close"]):hover:not([disabled])) ha-button::after { opacity: .15; }`,
  "ha-dialog": `:host(:not(#a)) { --ha-dialog-header-title-font-size: var(--ha-font-size-m); --ha-dialog-header-title-font-weight: 700; --ha-dialog-header-title-line-height: 20px; }`,
  "ha-more-info-dialog": `
    :host(:not(#a)) .title { align-items: center; text-align: center; margin: 0; }
    :host(:not(#a)) .title .breadcrumb { max-width: calc(100% + 8px); margin: 0 -4px; padding: 0 4px; font-size: 12px; }
    :host(:not(#a)) .title .main { font-size: var(--ha-font-size-m); font-weight: 700; line-height: 20px; }`,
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

// Attributes for the styles above: things a style sheet cannot see by itself
const mark = (tag, attribute, test) =>
  customElements.whenDefined(tag).then((cls) => {
    const updated = cls.prototype.updated;
    cls.prototype.updated = function (changed) {
      updated?.call(this, changed);
      this.toggleAttribute(attribute, test(this));
    };
    // those that are drawn already
    for (const el of everyElement(document)) if (el.localName === tag) el.requestUpdate();
  });
mark("more-info-light", "adw-on", (el) => el.stateObj?.state === "on");
mark("ha-icon-button", "adw-close", (el) => el.path === "M19,6.41L17.59,5L12,10.59L6.41,5L5,6.41L10.59,12L5,17.59L6.41,19L12,13.41L17.59,19L19,17.59L13.41,12L19,6.41Z");

/*
 * Icons. Every icon ends up in ha-svg-icon as a Material drawing; that drawing is
 * the key to GNOME's. Theirs fill a 16 px frame, so they get the margin Material
 * icons have built in.
 */
let icons;
let weather;
let iconsOn = false;
// The weather card draws in color, but takes a picture per state from the theme
const weatherSheet = new CSSStyleSheet();
document.adoptedStyleSheets = [...document.adoptedStyleSheets, weatherSheet];
let weatherShown = "";
const applyWeather = (color) => {
  const key = iconsOn && weather ? color : "";
  if (key === weatherShown) return;
  weatherShown = key;
  const picture = (d) =>
    `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 18 18"><path fill="${color}" d="${d}"/></svg>`)}")`;
  weatherSheet.replaceSync(
    key &&
      `html:root{--adw-weather:${color};--adw-weather-stock:0;--adw-weather-day:${picture(weather.partlycloudy)};--adw-weather-night:${picture(weather["partlycloudy-night"])};` +
        Object.entries(weather).filter(([state]) => !state.startsWith("partly")).map(([state, d]) => `--weather-icon-${state}:${picture(d)};`).join("") +
        "}"
  );
  for (const el of everyElement(document)) if (/weather/.test(el.localName)) el.requestUpdate?.();
};
// GNOME's menu is a sidebar button; Home Assistant also draws a valve's position with it
const isMenu = (el) => el.path?.startsWith("M3,6H21V8H3V6M3,11");
const swapped = (el) =>
  iconsOn && icons && !el.viewBox && !el.secondaryPath &&
  !(isMenu(el) && !["ha-icon-button", "ha-menu-button", "ha-button"].includes(el.getRootNode().host?.localName)) &&
  icons.get(el.path);
customElements.whenDefined("ha-svg-icon").then((cls) => {
  const render = cls.prototype.render;
  cls.prototype.render = function () {
    const icon = swapped(this);
    if (!icon) return render.call(this);
    const [path, secondaryPath] = [icon].flat();
    return render.call({ path, secondaryPath, viewBox: "-2 -2 20 20" });
  };
});
const applyIcons = async (wanted, color) => {
  if (wanted === iconsOn) return applyWeather(color);
  iconsOn = wanted;
  if (wanted && !icons) ({ default: icons, weather } = await import(`${base}icons.js`));
  applyWeather(getComputedStyle(root).getPropertyValue("--primary-text-color").trim());
  for (const el of everyElement(document)) if (el.localName === "ha-svg-icon") el.requestUpdate?.();
};

const root = document.documentElement;
const update = () => {
  const style = getComputedStyle(root);
  on = style.getPropertyValue("--adwaita-theme").trim() === "1";
  applyAccent(on, style.getPropertyValue("--adw-accent").trim());
  applyIcons(on && style.getPropertyValue("--adwaita-icons").trim() === "1", style.getPropertyValue("--primary-text-color").trim());
  for (const sheet of sheets.values()) sheet.disabled = !on;
};
update();
new MutationObserver(update).observe(root, { attributes: true, attributeFilter: ["style"] });
