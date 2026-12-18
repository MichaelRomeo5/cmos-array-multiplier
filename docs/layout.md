# From one cell to the full array

[Project overview](../README.md) · [Verification](verification.md)

I built the layout around three reusable cells. A small change in one cell can affect dozens of placements, so the most useful way to review the final design is to start with one copy of each cell.

## 1. Full adder

![Full-adder layout in Virtuoso](../assets/full-adder.jpg)

The adder reduces three one-bit inputs to a sum and carry. The sum stays at the current binary weight. The carry contributes to the next higher weight. Six standalone adder cells handle positions where the circuit needs addition without another partial product.

## 2. Multiply-and-add slice

![Multiply-and-add layout in Virtuoso](../assets/multiply-add.jpg)

I paired an AND gate with the full adder. Each slice forms one partial product and combines it with the incoming sum and carry. The design uses 56 of these slices and eight standalone AND gates, accounting for all 64 partial products. The remaining arithmetic includes six add-only cells and one half adder.

## 3. Register bit slice

![Transistor-level register cell layout](../assets/register-cell.png)

The register slice combines a D flip-flop with input selection logic. Its placement determines whether it stores an operand bit or a product bit. Reusing this cell across the two 8-bit operands and the 16-bit result accounts for 32 storage elements.

### 8-bit Register (X/Y)

![Eight register cells laid out as an input bank](../assets/input-bank.png)

X and Y each use a separate instance of this register layout. The two banks shift in their operands simultaneously and present them to the array in parallel.

### Product register

![Sixteen product register cells in four rows](../assets/product-bank.png)

The P bank captures all 16 result bits together. Its folded layout places the cells in four rows, keeping the register narrower than a single row of 16 cells.

## Integration and area

![Complete multiplier physical layout](../assets/multiplier.png)

The final bounding box covers 1,419.55 × 1,020.85 µm, or approximately 1.449 mm². The design met the documented functional tests but exceeded the area target. For a second revision I would measure unused routing space between rows and compare alternative register placements. I would then recheck design rules, schematic equivalence and extracted timing before accepting a smaller layout.

*Layout images come from pages 2–8 of the project report.*
