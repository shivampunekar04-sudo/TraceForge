# TraceForge

TraceForge is a small, self-contained PCB design utility for estimating copper trace width, voltage drop and I²R loss from current, allowable temperature rise, copper thickness and trace length.

## Run

```bash
python3 traceforge.py
python3 -m unittest discover -s tests -v
```

Open `traceforge.html` directly in a browser for the interactive dark-themed calculator. The **Export CSV** button downloads the two layer estimates.

Use **Check existing width** to estimate current for a known width on both layers.
It shares the copper and rise controls. The browser CSV contains the forward
sizing results only. Invalid sizing inputs clear the results and disable export.

## Compare routes against a DC drop budget

Run from the project root with Python 3.10+ and the standard library.

```bash
python route_cli.py
python route_cli.py --amps 2 --rise-c 10 --length-mm 50 --limit-mv 25 --pitch-mm 0.05 --copper-um 35 70 > routes.csv
python route_cli.py --help
```

The first command reproduces [six example routes](examples/routes.csv).
The second compares four routes. Each row gives the governing constraint,
minimum width, rounded route width and the resulting DC drop and power loss.
See the [worked sizing example](docs/routing.md) for the derivation.

Run `node --test tests/ui.cjs` with Node 20+ for the inline JavaScript
regressions. The test harness simulates DOM events and captures CSV data in
memory. Browser rendering and native download behavior need separate checks.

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
