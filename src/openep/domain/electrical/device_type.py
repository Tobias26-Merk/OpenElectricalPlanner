from __future__ import annotations

from enum import StrEnum


class DeviceType(StrEnum):
    """
    Defines the supported electrical device types.
    """

    OUTLET = "outlet"
    SWITCH = "switch"
    LIGHT = "light"
    SMOKE_DETECTOR = "smoke_detector"
    DATA_OUTLET = "data_outlet"
    TV_OUTLET = "tv_outlet"
    EV_CHARGER = "ev_charger"