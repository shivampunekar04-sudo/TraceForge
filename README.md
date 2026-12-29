# TraceForge

TraceForge is a small, self-contained PCB design utility for estimating copper trace width, voltage drop and I²R loss from current, allowable temperature rise, copper thickness and trace length.

## Run

```bash
python3 traceforge.py
python3 -m unittest discover -s tests -v
```

Open `traceforge.html` directly in a browser for the interactive dark-themed calculator. The **Export CSV** button downloads the two layer estimates.

## Reference fixture

For 2 A, 10 °C rise, 35 µm copper and 50 mm length, the model gives approximately:

| layer | width | drop | loss |
|---|---:|---:|---:|
| external | 0.781 mm | 63.0 mV | 126 mW |
| internal | 2.033 mm | 24.2 mV | 48.5 mW |

The equations use the legacy IPC-2221 estimator. This project deliberately labels its limits: it is **not IPC-2152 compliance software**, does not model a full PCB stack-up or thermal environment, and has no hardware validation. For comparison, see the KiCad PCB Calculator documentation, [section 4.2, page 7](https://docs.kicad.org/10.0/en/pcb_calculator/pcb_calculator.pdf#page=7).

## Validation

The tests independently check the reference fixture, inverse current/width round trips, length and current scaling, unit-bearing CSV output and invalid input handling. The calculator uses room-temperature copper resistivity of 1.724×10⁻⁸ Ω·m.

## Résumé bullet

Built TraceForge, a tested PCB trace-width and copper-loss calculator using the legacy IPC-2221 estimator; validated external/internal layer sizing, inverse current-width behavior, voltage drop and power loss across multiple input cases.
