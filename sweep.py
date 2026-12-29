"""Compare candidate copper thicknesses at a discrete routing pitch."""
from decimal import Decimal, ROUND_CEILING
from dataclasses import dataclass
import math
from budget import size


@dataclass(frozen=True)
class Route:
    layer: str
    copper_um: float
    limiting: str
    minimum_mm: float
    routed_mm: float
    routed_drop_mv: float
    routed_loss_mw: float


def compare(amps, rise, length_mm, limit_mv, pitch_mm, options=(17, 35, 70)):
    if not math.isfinite(pitch_mm) or pitch_mm <= 0:
        raise ValueError("pitch must be positive and finite")
    pitch = Decimal(str(pitch_mm))
    for copper in options:
        for layer in ("external", "internal"):
            r = size(amps, rise, copper, length_mm, limit_mv, layer)
            steps = (Decimal(str(r.selected_mm)) / pitch).to_integral_value(rounding=ROUND_CEILING)
            routed = float(steps * pitch)
            if not math.isfinite(routed) or routed < r.selected_mm:
                raise ValueError("unrepresentable routing width")
            ratio = r.selected_mm / routed
            yield Route(layer, copper, r.limiting, r.selected_mm, routed,
                        r.drop_mv * ratio, r.loss_mw * ratio)
