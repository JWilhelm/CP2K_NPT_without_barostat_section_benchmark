# Constant-pressure MD without a BAROSTAT section in CP2K

An MD input of CP2K with `ENSEMBLE NPT_I`, `NPT_F`, `NPT_IA`, `NPE_I` or `NPE_F` and no `&BAROSTAT` section
in `&MOTION &MD` starts and stops inside the first MD step with the message "An invalid set of cell vectors
was specified. The cell volume is too small". The cell is fine: the temperature of the barostat is set only
if the section is in the input, otherwise it stays at its initial value of -1 K and the barostat gets a
negative mass. With the pull request CP2K stops at the start with a message that names the missing section.

## Test set

Fixed before the runs, written by `make_inputs.py` into `inputs/` (list in `cases.txt`), 48 cases:

- the five ensembles with a barostat (`NPT_I`, `NPT_F`, `NPT_IA`, `NPE_I`, `NPE_F`) in four systems (32
  water molecules with a force field, 108 argon atoms, UO2 with the core-shell model of polarisable force
  fields, 32 water molecules with GFN1-xTB), each without `&BAROSTAT` section and with an empty one
  (`&BAROSTAT`, `&END BAROSTAT`): 40 cases;
- ensembles that must keep running without the section: `MSST` and `MSST_DAMPED` (argon, with and without
  the section, 4 cases), `NVE` and `NVT` (water with a force field, argon, 4 cases).

Every case is run on 1 and on 2 MPI ranks with the current CP2K master and with the pull request: 96 runs
per build.

## Files

- `make_inputs.py`, `force_eval_templates/`: write the inputs.
- `run_all.sh <cp2k.psmp> <run folder> <MPI ranks> <runs at the same time>`: runs all cases with one build;
  `run_both_builds.sh <cp2k.psmp of the current CP2K master> <cp2k.psmp of the pull request>`: all four sets of runs.
- `runs/<build>_n<ranks>/`: outputs (`.out`) and energy files (`-1.ener`) of all runs;
  `<build>` is `current_master` or `this_pull_request`.
- `make_table.py`: writes `table_all_cases.md`, the table of all test cases (how each run ends, the error
  message or the potential energy of the last step) and the counts.
- `neutral_paths.py`: the outputs were made on a cluster; the account name, the node names and the scratch
  path that CP2K prints were replaced by `user`, `node` and `/scratch/... with this script.

## Result

All numbers are in `table_all_cases.md`.

- Without the section, in an ensemble with a barostat (40 runs): the current CP2K master stops inside MD
  step 1 in all 40, with five different messages, none of which names the barostat ("The cell volume is too
  small" 24, "Potential energy is an abnormal value (NaN/Inf)" 8, "Cholesky decompose failed" 4, "CPASSERT
  failed" 2, "Error in diagonalisation" 2). With the pull request all 40 stop at the start, before any MD
  step, with "A constant pressure ensemble has been requested, but no barostat has been defined. Add a
  BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)."
- All other inputs (56 runs: empty `&BAROSTAT` section, MSST, MSST_DAMPED, NVE, NVT): both builds run all
  steps and print the same potential energy in the last step.
