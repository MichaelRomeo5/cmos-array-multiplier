# 8×8 CMOS array multiplier

**Michael Romeo · University of South Florida · CMOS VLSI Design · Fall 2026**

I designed and laid out the full adder, multiply-and-add cell and register bit slice, then integrated the arithmetic array and all three registers in Cadence Virtuoso. The finished circuit accepts two serial operands and returns a 16-bit unsigned product. A separate scan mode connects all 32 register bits for testing.

**[Open the interactive showcase](https://michaelromeo5.github.io/cmos-array-multiplier/)** · Explore six layout views and ten simulation traces in your browser. Both input registers use the same design, shown once under **8-bit Register (X/Y)**.

![Final Virtuoso layout with the input registers above the arithmetic array and product register below](assets/multiplier.png)

*Final layout, 1,419.55 × 1,020.85 µm. The repeated arithmetic cells occupy the center. The product register folds into four rows beneath them.*

[Explore the cell layouts](docs/layout.md) · [Read the waveforms](docs/verification.md) · [Check a result](verification/check.py)

## Normal Mode Datapath (TEST = 0)

```mermaid
flowchart TD
  X["X_IN"] --> XR["8-bit X register"]
  Y["Y_IN"] --> YR["8-bit Y register"]
  XR --> A["64 partial-product bits"]
  YR --> A
  A --> C["Carry-save array"]
  C --> F["Final carry-propagate addition"]
  F --> P["16-bit product register"]
  P --> O["P_OUT • MSB first"]
```

The two 8-bit input registers use an identical register design and shift simultaneously on a shared clock. Once the operands are stable, the array combines partial products without waiting for a full carry propagation at every row. The final adder resolves the remaining sum and carry. A parallel load captures the product, then the output register shifts it out one bit at a time.

## Test Mode (TEST = 1)

In test mode, the 8-bit X register, 8-bit Y register,
and 16-bit product register form a 32-bit serial scan
chain. Data enters through SCAN_IN and exits through
P_OUT, allowing register functionality to be verified
independently of the multiplication circuitry.

## Results and trade-offs

| Result | Evidence |
| --- | --- |
| **10 of 10 documented tests passed at 20 MHz** | Eight multiplication cases and two scan patterns in post-layout simulation |
| **133.33 MHz** | Maximum verified schematic frequency at a 7.5 ns clock period. |
| **1.449 mm²** | Final layout exceeded the area target. A second layout pass would focus on cell pitch and routing space. |

## Example output

For **12 × 29**, the output word is `0000 0001 0101 1100` (348). The blue trace at the bottom is the serial output. [Follow the load and shift sequence](docs/verification.md).

![Cadence layout simulation for 12 × 29 showing the load pulse and serial product](assets/12x29.png)

For offline viewing, download [index.html](index.html) and open it in a browser. All figures are embedded.

## Contributions and scope

- **My work** — transistor-level cell design, physical layout of the reusable arithmetic and register cells, and integration into the complete multiplier layout.
- **Teammate** — top-level multiplier and register schematics, testbenches, stimulus timing, simulation, verification and report preparation.

This repository documents our university design using selected figures from the team report. The reference checker is a companion tool written for this portfolio. The Cadence databases, process files and simulation environment are excluded.
