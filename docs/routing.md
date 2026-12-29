# Why a 0.781 mm estimate becomes a 2.00 mm route

Take a single 50 mm trace carrying 2 A with 35 µm copper, 10 °C allowed rise
and 25 mV allocated to this conductor. The return path needs its own budget.

1. The legacy thermal model gives 0.781 mm externally and 2.033 mm internally.
2. Ohm's law caps resistance at 0.025 V / 2 A = 12.5 mΩ. From R = ρL/(wt),
   width must be at least 1.97029 mm (rounded here) on either layer.
3. Choose the larger of the two minima for each layer. Round **up** to a
   multiple of 0.05 mm using the unrounded value.
4. Recompute drop and loss using the routed geometry.

| Layer | Governing constraint | Route | Drop | Loss |
|---|---|---:|---:|---:|
| External | DC drop | 2.00 mm | 24.63 mV | 49.26 mW |
| Internal | Temperature rise | 2.05 mm | 24.03 mV | 48.06 mW |

## Try a longer trace

Run `python route_cli.py --length-mm 100 --copper-um 35`.
Doubling length doubles the electrical minimum to about 3.941 mm.
The thermal estimate stays fixed because this model omits length.
Both layers now require 3.95 mm on the same grid.

The grid is a width increment, separate from clearance and etch tolerances.
Actual copper thickness, hot resistance, vias, pads, neck-downs and the board's
thermal environment can change the result. These estimates use room-temperature
resistivity and a uniform rectangular section. Verify finished dimensions with
the fabricator and measure the assembled board before relying on a limit.
