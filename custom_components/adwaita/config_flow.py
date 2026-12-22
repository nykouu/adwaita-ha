"""Setup and options for the Adwaita themes."""

from collections.abc import Mapping
from typing import Any

import voluptuous as vol

from homeassistant.config_entries import (
    ConfigEntry,
    ConfigFlow,
    ConfigFlowResult,
    OptionsFlow,
)
from homeassistant.core import callback

from .const import CONF_FLAMINGO, CONF_ICONS, DOMAIN


def _schema(options: Mapping[str, Any]) -> vol.Schema:
    """Return the form."""
    return vol.Schema(
        {
            vol.Required(key, default=options.get(key, True)): bool
            for key in (CONF_FLAMINGO, CONF_ICONS)
        }
    )


class AdwaitaConfigFlow(ConfigFlow, domain=DOMAIN):
    """Set up the themes."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Ask what to add."""
        if user_input is not None:
            return self.async_create_entry(title="Adwaita", data={}, options=user_input)
        return self.async_show_form(step_id="user", data_schema=_schema({}))

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlow:
        """Return the options."""
        return AdwaitaOptionsFlow()


class AdwaitaOptionsFlow(OptionsFlow):
    """Change what is added."""

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Ask what to add."""
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        return self.async_show_form(
            step_id="init",
            data_schema=_schema(self.config_entry.options),
        )
