"""Constants for the Wahoo Fitness integration."""

from __future__ import annotations

from typing import TYPE_CHECKING, Final

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry

DOMAIN: Final = "wahoo_fitness"
MANUFACTURER: Final = "Wahoo Fitness"

CONF_MODEL: Final = "model"
CONF_NAME: Final = "name"
CONF_ADDRESS: Final = "address"
CONF_READ_ONLY: Final = "read_only"

MODEL_KICKR_BIKE: Final = "kickr_bike"
MODEL_HEADWIND: Final = "headwind"
KICKR_V5_NAME: Final = "WAHOO KICKR 7BF6"

MODEL_NAMES: Final[dict[str, str]] = {
    MODEL_KICKR_BIKE: "KICKR BIKE",
    MODEL_HEADWIND: "KICKR HEADWIND",
}

MODEL_NAME_PREFIXES: Final[dict[str, tuple[str, ...]]] = {
    MODEL_KICKR_BIKE: ("KICKR BIKE", KICKR_V5_NAME),
    MODEL_HEADWIND: ("HEADWIND", "KICKR HEADWIND"),
}

def kickr_read_only(entry: ConfigEntry) -> bool:
    """Return the configured FTMS mode, defaulting the supported KICKR v5 to read-only."""
    return entry.options.get(
        CONF_READ_ONLY, entry.data[CONF_NAME].strip().upper() == KICKR_V5_NAME
    )


# Reconnect/watchdog tuning
CONNECT_TIMEOUT: Final = 25.0
RECONNECT_DELAY: Final = 5.0
DATA_WATCHDOG: Final = 12.0
CONTROL_RETRY_INTERVAL: Final = 30.0
PUSH_INTERVAL: Final = 1.0

# KICKR BIKE limits
MAX_TARGET_POWER: Final = 2000
MIN_GRADE: Final = -15.0
MAX_GRADE: Final = 20.0

# Control modes exposed by the select entity
MODE_OFF: Final = "off"
MODE_ERG: Final = "erg"
MODE_SIMULATION: Final = "simulation"
CONTROL_MODES: Final[dict[str, str]] = {
    MODE_OFF: "Off",
    MODE_ERG: "ERG (target power)",
    MODE_SIMULATION: "Simulation (grade)",
}
CONTROL_MODE_BY_LABEL: Final[dict[str, str]] = {
    label: mode for mode, label in CONTROL_MODES.items()
}
