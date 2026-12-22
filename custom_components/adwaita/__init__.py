"""Adwaita for Home Assistant: adds the themes, their script and their fonts."""

from typing import Any

import yaml

from homeassistant.components.frontend import add_extra_js_url, remove_extra_js_url
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EVENT_THEMES_UPDATED
from homeassistant.core import Event, HomeAssistant, callback
from homeassistant.loader import async_get_integration

from .const import CONF_FLAMINGO, CONF_ICONS, DOMAIN, FRONTEND, THEMES

# The frontend's own keys. Home Assistant has no API for adding themes.
FRONTEND_THEMES = "frontend_themes"
FRONTEND_STORE = "frontend_themes_store"
FRONTEND_DEFAULTS = ("frontend_default_theme", "frontend_default_dark_theme")


# What the script and the styles look for when GNOME's icons are on
ICON_VARIABLES = {"adwaita-icons": "1", "adw-header-icon": "20px"}


def _load_themes(flamingo: bool, icons: bool) -> dict[str, Any]:
    """Read the theme files."""
    names = ["adwaita.yaml", *(["flamingo.yaml"] if flamingo else [])]
    themes: dict[str, Any] = {}
    for name in names:
        themes |= yaml.safe_load((THEMES / name).read_text(encoding="utf-8"))
    if icons:
        themes = {name: {**theme, **ICON_VARIABLES} for name, theme in themes.items()}
    return themes


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Add the script and the themes."""
    integration = await async_get_integration(hass, DOMAIN)
    # The version is in the address, so browsers fetch the files of an update
    url = f"/{DOMAIN}/{integration.version}"
    if hass.data.get(DOMAIN) != url:
        await hass.http.async_register_static_paths(
            [StaticPathConfig(url, str(FRONTEND), True)]
        )
        hass.data[DOMAIN] = url

    themes = await hass.async_add_executor_job(
        _load_themes,
        entry.options.get(CONF_FLAMINGO, True),
        entry.options.get(CONF_ICONS, True),
    )

    # The default themes last seen: the frontend forgets them on a reload, and
    # writes its own store late
    defaults: dict[str, Any] = {}
    if store := hass.data.get(FRONTEND_STORE):
        defaults.update(await store.async_load() or {})

    @callback
    def add_themes(_: Event | None = None) -> None:
        """Add the themes, also after the frontend reloaded its own."""
        current = hass.data[FRONTEND_THEMES]
        # A theme of the same name in configuration.yaml is the user's choice
        missing = {name: theme for name, theme in themes.items() if name not in current}
        if not missing:
            defaults.update({key: hass.data.get(key) for key in FRONTEND_DEFAULTS})
            return
        hass.data[FRONTEND_THEMES] = {**current, **missing}
        for key in FRONTEND_DEFAULTS:
            if defaults.get(key) in missing:
                hass.data[key] = defaults[key]
        hass.bus.async_fire(EVENT_THEMES_UPDATED)

    @callback
    def remove_themes() -> None:
        """Take the themes out again."""
        hass.data[FRONTEND_THEMES] = {
            name: theme
            for name, theme in hass.data[FRONTEND_THEMES].items()
            if theme is not themes.get(name)
        }
        for key, fallback in zip(FRONTEND_DEFAULTS, ("default", None), strict=True):
            if hass.data.get(key) not in (
                None,
                "default",
                *hass.data[FRONTEND_THEMES],
            ):
                hass.data[key] = fallback
        hass.bus.async_fire(EVENT_THEMES_UPDATED)

    script = f"{url}/adwaita.js"
    add_extra_js_url(hass, script)
    add_themes()

    # Last registered runs first: stop listening, then remove
    entry.async_on_unload(remove_themes)
    entry.async_on_unload(lambda: remove_extra_js_url(hass, script))
    entry.async_on_unload(hass.bus.async_listen(EVENT_THEMES_UPDATED, add_themes))
    entry.async_on_unload(entry.add_update_listener(_async_reload))
    return True


async def _async_reload(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Apply changed options."""
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload; what was added is removed by the callbacks above."""
    return True
