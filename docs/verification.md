# Reading the simulation results

[Project overview](../README.md) · [Physical design](layout.md)

Our team reported eight multiplication passes and two scan passes at **20 MHz**. The linked traces are the layout captures from pages 19–28 of the final report. The words in this table are arithmetic expectations, calculated independently of the plots.

| Inputs | Product | Expected serial word, MSB first | Coverage | Trace |
| --- | ---: | --- | --- | --- |
| 0 × 0 | 0 | `0000000000000000` | Zero baseline | [p. 19](../assets/0x0.png) |
| 0 × 255 | 0 | `0000000000000000` | Zero with every Y bit set | [p. 20](../assets/0x255.png) |
| 1 × 255 | 255 | `0000000011111111` | Identity and leading zeros | [p. 21](../assets/1x255.png) |
| 12 × 29 | 348 | `0000000101011100` | Carry into the upper byte | [p. 22](../assets/12x29.png) |
| 19 × 91 | 1,729 | `0000011011000001` | Separated runs of ones | [p. 23](../assets/19x91.png) |
| 83 × 97 | 8,051 | `0001111101110011` | Mixed bits across both bytes | [p. 24](../assets/83x97.png) |
| 170 × 204 | 34,680 | `1000011101111000` | Repeating patterns with bit 15 set | [p. 25](../assets/170x204.png) |
| 255 × 255 | 65,025 | `1111111000000001` | Largest unsigned product | [p. 26](../assets/255x255.png) |

## Reading 12 × 29

![Post-layout transient response for 12 times 29](../assets/12x29.png)

1. Follow `XY_SHIFT` during the first eight clock cycles. The input registers take in `00001100` and `00011101` in parallel with one another, one bit per input per clock.
2. Find the `P_LOAD` pulse near 0.8 µs. The first product bit becomes available after the load edge. Starting one shift late loses that first bit.
3. Read `P_OUT` between transitions, one bit every 50 ns. The expected groups are `0000 0001 0101 1100`, or `0x015C`. The high byte contributes 256 and the low byte contributes 92, giving 348.

The maximum-input case makes a useful second check. For 255 × 255, the low byte is just 1. Checking only that byte would miss a fault that zeroed the entire upper byte.

## Scan mode

With `TEST` high the three registers behave as one 32-bit shift path between `SCAN_IN` and `P_OUT`. This isolates serial register behavior from the multiplication logic.

| Pattern | What to look for |
| --- | --- |
| [All ones](../assets/scan-ones.png) | A sustained high output after the initial state shifts out. |
| [Alternating zeros and ones](../assets/scan-alternating.png) | Repeated transitions at the output. A stuck value could pass the first check but fails this one. |

## Timing boundary

| Model | Clock period | Frequency | Reported outcome |
| --- | ---: | ---: | --- |
| Extracted layout | 50 ns | 20 MHz | All ten documented cases passed |
| Schematic | 7.5 ns | 133.33 MHz | Correct product |
| Schematic | 6.25 ns | 160 MHz | Incorrect product |

The maximum verified schematic frequency was **133.33 MHz (7.5 ns)**. The extracted layout passed all ten test cases at **20 MHz (50 ns)**.

## Reproduce the arithmetic check

From the repository root, run `python3 verification/check.py`. To compare a word read from a waveform, run `python3 verification/check.py 12 29 0000000101011100`. The first character is bit 15. The checker reports mismatched bit positions and exits with status 1 on a mismatch. It does not parse images or run Spectre.
