# SWYNEX Task 01: Specify Logic

Logic specification and validation for a simulated digital controller (synthetic practice data only).

## Files
- `practice-data.csv`, `data-dictionary.csv`, `validation-template.csv` - original supplied files (unchanged)
- `truth_table_working.csv` - truth table + computed output + validation status (16 supplied rows + 2 synthetic rows)
- `validation.csv` - filled validation-template (3 cases: expected / observed / evidence)
- `run.py` - script that reads the truth table, applies the logic and flags bad inputs
- `screenshots/` - add screenshots of the truth table and validation results

## Workflow (original -> output)
`practice-data.csv` -> `run.py` (applies logic, adds synthetic rows) -> `truth_table_working.csv` -> `validation.csv`

## Clock / Reset Assumptions
- Synchronous design; output updates on the **rising (positive) clock edge**.
- Single-cycle, steady-state behaviour: the truth table shows the output after one clock edge with stable inputs (no setup/hold or glitch modelling).
- **Reset is active-high and dominant**: when `reset = 1`, output = 0 regardless of other inputs.
- Reset is treated as synchronous (sampled on the clock edge).

## Logic
`output = ~reset & enable & input_a & input_b`

Output is 1 only for reset=0, enable=1, input_a=1, input_b=1 (case T08).

## Input Assumptions
- `reset, enable, input_a, input_b, expected_output` are binary (0 or 1). `case_id` is text.
- Blank cells are flagged `INVALID / MISSING_INPUT` (never silently changed to 0).
- Values other than 0/1 are flagged `INVALID / CONSTRAINT_VIOLATION`.

## Validation Summary
1. **Normal:** all 16 rows (T01-T16) matched `expected_output`.
2. **Missing input:** synthetic `T17_SYN` (blank input_a) flagged as missing.
3. **Constraint violation:** synthetic `T18_SYN` (input_a = 8) flagged as invalid.

## How to Reproduce
`python3 run.py` (Python 3, no extra libraries) regenerates `truth_table_working.csv`.

## Limitations
- Synthetic practice data only.
- Combinational view of a clocked block; no timing, metastability or multi-cycle behaviour.
