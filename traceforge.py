"""Legacy IPC-2221 trace-width estimator.

This is a calculator model, not IPC-2152 compliance software and not a hardware
validation tool. Dimensions are SI at the public API boundary.
"""
from __future__ import annotations

from dataclasses import dataclass
import csv
import io
import math

RHO_CU = 1.724e-8  # ohm metre, room temperature
MIL_TO_M = 25.4e-6


@dataclass(frozen=True)
class TraceResult:
    layer: str
    width_mm: float
    drop_mV: float
    loss_mW: float
    area_mil2: float
    resistance_mohm: float


def validate_inputs(current_a: float, rise_c: float, copper_um: float, length_mm: float) -> None:
    values = {"current": current_a, "temperature rise": rise_c,
              "copper thickness": copper_um, "length": length_mm}
    for name, value in values.items():
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f"{name} must be a finite positive number")
    if copper_um > 1000:
        raise ValueError("copper thickness must be at most 1000 µm")


def width_mm(current_a: float, rise_c: float, copper_um: float, layer: str) -> float:
    """Return width from legacy IPC-2221 current-vs-area power law."""
    if layer not in {"external", "internal"}:
        raise ValueError("layer must be external or internal")
    validate_inputs(current_a, rise_c, copper_um, 1.0)
    k = 0.048 if layer == "external" else 0.024
    area_mil2 = (current_a / (k * rise_c ** 0.44)) ** (1 / 0.725)
    thickness_mil = copper_um / 25.4  # µm -> mil
    return area_mil2 / thickness_mil * MIL_TO_M * 1e3


def current_for_width(width_mm: float, rise_c: float, copper_um: float, layer: str) -> float:
    """Invert the legacy area equation for a specified trace geometry."""
    validate_inputs(1, rise_c, copper_um, 1)
    if not math.isfinite(width_mm) or width_mm <= 0:
        raise ValueError("width must be finite and positive")
    if layer not in ("external", "internal"):
        raise ValueError("unknown layer")
    area = (width_mm / 0.0254) * (copper_um / 25.4)
    k = 0.048 if layer == "external" else 0.024
    result = k * rise_c ** 0.44 * area ** 0.725
    if not math.isfinite(result) or result <= 0:
        raise ValueError("geometry outside calculation range")
    return result


def estimate(current_a: float, rise_c: float, copper_um: float, length_mm: float,
             layer: str) -> TraceResult:
    validate_inputs(current_a, rise_c, copper_um, length_mm)
    width = width_mm(current_a, rise_c, copper_um, layer)
    area_m2 = width * 1e-3 * copper_um * 1e-6
    resistance = RHO_CU * (length_mm * 1e-3) / area_m2
    drop = current_a * resistance
    return TraceResult(layer, width, drop * 1e3, current_a * drop * 1e3,
                       area_m2 / (MIL_TO_M ** 2), resistance * 1e3)


def export_csv(results: list[TraceResult]) -> str:
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["layer", "width_mm", "drop_mV", "loss_mW", "area_mil2", "resistance_mohm"])
    for item in results:
        writer.writerow([item.layer, f"{item.width_mm:.6f}", f"{item.drop_mV:.6f}",
                         f"{item.loss_mW:.6f}", f"{item.area_mil2:.6f}",
                         f"{item.resistance_mohm:.6f}"])
    return out.getvalue()


if __name__ == "__main__":
    fixture = dict(current_a=2.0, rise_c=10.0, copper_um=35.0, length_mm=50.0)
    results = [estimate(**fixture, layer=layer) for layer in ("external", "internal")]
    print(export_csv(results), end="")
