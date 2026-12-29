"""Combine the thermal estimate with a DC voltage-drop constraint."""
from dataclasses import dataclass
import math
from traceforge import RHO_CU, width_mm


@dataclass(frozen=True)
class Budget:
    layer: str
    thermal_mm: float
    electrical_mm: float
    selected_mm: float
    limiting: str
    drop_mv: float
    loss_mw: float


def size(amps, rise, copper_um, length_mm, limit_mv, layer):
    thermal = width_mm(amps, rise, copper_um, layer)
    for value in (length_mm, limit_mv):
        if not math.isfinite(value) or value <= 0:
            raise ValueError("length and drop limit must be positive and finite")
    # R = rho L / (width * thickness). Convert mV and µm to SI.
    electrical = RHO_CU * length_mm * amps * 1e9 / copper_um / limit_mv
    width = max(thermal, electrical)
    drop = limit_mv * (electrical / width)
    loss = amps * drop
    if not all(math.isfinite(x) and x > 0 for x in (thermal, electrical, drop, loss)):
        raise ValueError("outside calculation range")
    limiting = "thermal" if thermal >= electrical else "drop"
    return Budget(layer, thermal, electrical, width, limiting, drop, loss)
