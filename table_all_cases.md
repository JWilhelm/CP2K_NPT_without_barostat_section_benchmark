| case | MPI ranks | the current CP2K master | this pull request | same energy |
|---|---|---|---|---|
| water-NPT_I-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| water-NPT_I-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| water-NPT_I-empty_barostat_section | 1 | runs all 20 steps, E_pot = -0.509535694 | runs all 20 steps, E_pot = -0.509535694 | yes |
| water-NPT_I-empty_barostat_section | 2 | runs all 20 steps, E_pot = -0.509535694 | runs all 20 steps, E_pot = -0.509535694 | yes |
| water-NPT_F-no_barostat_section | 1 | stops inside MD step 1: "Potential energy is an abnormal value (NaN/Inf)." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| water-NPT_F-no_barostat_section | 2 | stops inside MD step 1: "Potential energy is an abnormal value (NaN/Inf)." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| water-NPT_F-empty_barostat_section | 1 | runs all 20 steps, E_pot = -0.502503663 | runs all 20 steps, E_pot = -0.502503663 | yes |
| water-NPT_F-empty_barostat_section | 2 | runs all 20 steps, E_pot = -0.502503663 | runs all 20 steps, E_pot = -0.502503663 | yes |
| water-NPT_IA-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| water-NPT_IA-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| water-NPT_IA-empty_barostat_section | 1 | runs all 20 steps, E_pot = -0.509535694 | runs all 20 steps, E_pot = -0.509535694 | yes |
| water-NPT_IA-empty_barostat_section | 2 | runs all 20 steps, E_pot = -0.509535694 | runs all 20 steps, E_pot = -0.509535694 | yes |
| water-NPE_I-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| water-NPE_I-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| water-NPE_I-empty_barostat_section | 1 | runs all 20 steps, E_pot = -0.499242072 | runs all 20 steps, E_pot = -0.499242072 | yes |
| water-NPE_I-empty_barostat_section | 2 | runs all 20 steps, E_pot = -0.499242072 | runs all 20 steps, E_pot = -0.499242072 | yes |
| water-NPE_F-no_barostat_section | 1 | stops inside MD step 1: "Potential energy is an abnormal value (NaN/Inf)." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| water-NPE_F-no_barostat_section | 2 | stops inside MD step 1: "Potential energy is an abnormal value (NaN/Inf)." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| water-NPE_F-empty_barostat_section | 1 | runs all 20 steps, E_pot = -0.484163518 | runs all 20 steps, E_pot = -0.484163518 | yes |
| water-NPE_F-empty_barostat_section | 2 | runs all 20 steps, E_pot = -0.484163518 | runs all 20 steps, E_pot = -0.484163518 | yes |
| argon-NPT_I-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| argon-NPT_I-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| argon-NPT_I-empty_barostat_section | 1 | runs all 20 steps, E_pot = -0.170502106 | runs all 20 steps, E_pot = -0.170502106 | yes |
| argon-NPT_I-empty_barostat_section | 2 | runs all 20 steps, E_pot = -0.170502106 | runs all 20 steps, E_pot = -0.170502106 | yes |
| argon-NPT_F-no_barostat_section | 1 | stops inside MD step 1: "CPASSERT failed" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| argon-NPT_F-no_barostat_section | 2 | stops inside MD step 1: "CPASSERT failed" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| argon-NPT_F-empty_barostat_section | 1 | runs all 20 steps, E_pot = -0.172671191 | runs all 20 steps, E_pot = -0.172671191 | yes |
| argon-NPT_F-empty_barostat_section | 2 | runs all 20 steps, E_pot = -0.172671191 | runs all 20 steps, E_pot = -0.172671191 | yes |
| argon-NPT_IA-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| argon-NPT_IA-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| argon-NPT_IA-empty_barostat_section | 1 | runs all 20 steps, E_pot = -0.170502106 | runs all 20 steps, E_pot = -0.170502106 | yes |
| argon-NPT_IA-empty_barostat_section | 2 | runs all 20 steps, E_pot = -0.170502106 | runs all 20 steps, E_pot = -0.170502106 | yes |
| argon-NPE_I-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| argon-NPE_I-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| argon-NPE_I-empty_barostat_section | 1 | runs all 20 steps, E_pot = -0.178502171 | runs all 20 steps, E_pot = -0.178502171 | yes |
| argon-NPE_I-empty_barostat_section | 2 | runs all 20 steps, E_pot = -0.178502171 | runs all 20 steps, E_pot = -0.178502171 | yes |
| argon-NPE_F-no_barostat_section | 1 | stops inside MD step 1: "Error in diagonalisation" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| argon-NPE_F-no_barostat_section | 2 | stops inside MD step 1: "Error in diagonalisation" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| argon-NPE_F-empty_barostat_section | 1 | runs all 20 steps, E_pot = -0.178605482 | runs all 20 steps, E_pot = -0.178605482 | yes |
| argon-NPE_F-empty_barostat_section | 2 | runs all 20 steps, E_pot = -0.178605482 | runs all 20 steps, E_pot = -0.178605482 | yes |
| uo2-NPT_I-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| uo2-NPT_I-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| uo2-NPT_I-empty_barostat_section | 1 | runs all 10 steps, E_pot = -118.496485035 | runs all 10 steps, E_pot = -118.496485035 | yes |
| uo2-NPT_I-empty_barostat_section | 2 | runs all 10 steps, E_pot = -118.496485035 | runs all 10 steps, E_pot = -118.496485035 | yes |
| uo2-NPT_F-no_barostat_section | 1 | stops inside MD step 1: "Potential energy is an abnormal value (NaN/Inf)." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| uo2-NPT_F-no_barostat_section | 2 | stops inside MD step 1: "Potential energy is an abnormal value (NaN/Inf)." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| uo2-NPT_F-empty_barostat_section | 1 | runs all 10 steps, E_pot = -118.497426807 | runs all 10 steps, E_pot = -118.497426807 | yes |
| uo2-NPT_F-empty_barostat_section | 2 | runs all 10 steps, E_pot = -118.497426807 | runs all 10 steps, E_pot = -118.497426807 | yes |
| uo2-NPT_IA-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| uo2-NPT_IA-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| uo2-NPT_IA-empty_barostat_section | 1 | runs all 10 steps, E_pot = -118.496485035 | runs all 10 steps, E_pot = -118.496485035 | yes |
| uo2-NPT_IA-empty_barostat_section | 2 | runs all 10 steps, E_pot = -118.496485035 | runs all 10 steps, E_pot = -118.496485035 | yes |
| uo2-NPE_I-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| uo2-NPE_I-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| uo2-NPE_I-empty_barostat_section | 1 | runs all 10 steps, E_pot = -118.509279448 | runs all 10 steps, E_pot = -118.509279448 | yes |
| uo2-NPE_I-empty_barostat_section | 2 | runs all 10 steps, E_pot = -118.509279448 | runs all 10 steps, E_pot = -118.509279448 | yes |
| uo2-NPE_F-no_barostat_section | 1 | stops inside MD step 1: "Potential energy is an abnormal value (NaN/Inf)." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| uo2-NPE_F-no_barostat_section | 2 | stops inside MD step 1: "Potential energy is an abnormal value (NaN/Inf)." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| uo2-NPE_F-empty_barostat_section | 1 | runs all 10 steps, E_pot = -118.509419560 | runs all 10 steps, E_pot = -118.509419560 | yes |
| uo2-NPE_F-empty_barostat_section | 2 | runs all 10 steps, E_pot = -118.509419560 | runs all 10 steps, E_pot = -118.509419560 | yes |
| waterxtb-NPT_I-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| waterxtb-NPT_I-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| waterxtb-NPT_I-empty_barostat_section | 1 | runs all 5 steps, E_pot = -185.054441313 | runs all 5 steps, E_pot = -185.054441313 | yes |
| waterxtb-NPT_I-empty_barostat_section | 2 | runs all 5 steps, E_pot = -185.054441313 | runs all 5 steps, E_pot = -185.054441313 | yes |
| waterxtb-NPT_F-no_barostat_section | 1 | stops inside MD step 1: "Cholesky decompose failed: the matrix is not positive definite or ill-conditioned." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| waterxtb-NPT_F-no_barostat_section | 2 | stops inside MD step 1: "Cholesky decompose failed: the matrix is not positive definite or ill-conditioned." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| waterxtb-NPT_F-empty_barostat_section | 1 | runs all 5 steps, E_pot = -185.055202407 | runs all 5 steps, E_pot = -185.055202407 | yes |
| waterxtb-NPT_F-empty_barostat_section | 2 | runs all 5 steps, E_pot = -185.055202407 | runs all 5 steps, E_pot = -185.055202407 | yes |
| waterxtb-NPT_IA-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| waterxtb-NPT_IA-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| waterxtb-NPT_IA-empty_barostat_section | 1 | runs all 5 steps, E_pot = -185.054441313 | runs all 5 steps, E_pot = -185.054441313 | yes |
| waterxtb-NPT_IA-empty_barostat_section | 2 | runs all 5 steps, E_pot = -185.054441313 | runs all 5 steps, E_pot = -185.054441313 | yes |
| waterxtb-NPE_I-no_barostat_section | 1 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| waterxtb-NPE_I-no_barostat_section | 2 | stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| waterxtb-NPE_I-empty_barostat_section | 1 | runs all 5 steps, E_pot = -185.051026804 | runs all 5 steps, E_pot = -185.051026804 | yes |
| waterxtb-NPE_I-empty_barostat_section | 2 | runs all 5 steps, E_pot = -185.051026804 | runs all 5 steps, E_pot = -185.051026804 | yes |
| waterxtb-NPE_F-no_barostat_section | 1 | stops inside MD step 1: "Cholesky decompose failed: the matrix is not positive definite or ill-conditioned." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| waterxtb-NPE_F-no_barostat_section | 2 | stops inside MD step 1: "Cholesky decompose failed: the matrix is not positive definite or ill-conditioned." | stops at the start, before any MD step: "A constant pressure ensemble has been requested, but no barostat has been defined. Add a BAROSTAT section to the MD section (it may be empty: all its keywords have defaults)." | - |
| waterxtb-NPE_F-empty_barostat_section | 1 | runs all 5 steps, E_pot = -185.058466909 | runs all 5 steps, E_pot = -185.058466909 | yes |
| waterxtb-NPE_F-empty_barostat_section | 2 | runs all 5 steps, E_pot = -185.058466909 | runs all 5 steps, E_pot = -185.058466909 | yes |
| argonshock-MSST-no_barostat_section | 1 | runs all 10 steps, E_pot = 400.621469679 | runs all 10 steps, E_pot = 400.621469679 | yes |
| argonshock-MSST-no_barostat_section | 2 | runs all 10 steps, E_pot = 400.621469679 | runs all 10 steps, E_pot = 400.621469679 | yes |
| argonshock-MSST_DAMPED-no_barostat_section | 1 | runs all 10 steps, E_pot = 400.621469679 | runs all 10 steps, E_pot = 400.621469679 | yes |
| argonshock-MSST_DAMPED-no_barostat_section | 2 | runs all 10 steps, E_pot = 400.621469679 | runs all 10 steps, E_pot = 400.621469679 | yes |
| argonshock-MSST-empty_barostat_section | 1 | runs all 10 steps, E_pot = 400.621469679 | runs all 10 steps, E_pot = 400.621469679 | yes |
| argonshock-MSST-empty_barostat_section | 2 | runs all 10 steps, E_pot = 400.621469679 | runs all 10 steps, E_pot = 400.621469679 | yes |
| argonshock-MSST_DAMPED-empty_barostat_section | 1 | runs all 10 steps, E_pot = 400.621469679 | runs all 10 steps, E_pot = 400.621469679 | yes |
| argonshock-MSST_DAMPED-empty_barostat_section | 2 | runs all 10 steps, E_pot = 400.621469679 | runs all 10 steps, E_pot = 400.621469679 | yes |
| water-NVE-no_barostat_section | 1 | runs all 20 steps, E_pot = -0.516647835 | runs all 20 steps, E_pot = -0.516647835 | yes |
| water-NVE-no_barostat_section | 2 | runs all 20 steps, E_pot = -0.516647835 | runs all 20 steps, E_pot = -0.516647835 | yes |
| water-NVT-no_barostat_section | 1 | runs all 20 steps, E_pot = -0.499599598 | runs all 20 steps, E_pot = -0.499599598 | yes |
| water-NVT-no_barostat_section | 2 | runs all 20 steps, E_pot = -0.499599598 | runs all 20 steps, E_pot = -0.499599598 | yes |
| argon-NVE-no_barostat_section | 1 | runs all 20 steps, E_pot = -0.167313319 | runs all 20 steps, E_pot = -0.167313319 | yes |
| argon-NVE-no_barostat_section | 2 | runs all 20 steps, E_pot = -0.167313319 | runs all 20 steps, E_pot = -0.167313319 | yes |
| argon-NVT-no_barostat_section | 1 | runs all 20 steps, E_pot = -0.170199819 | runs all 20 steps, E_pot = -0.170199819 | yes |
| argon-NVT-no_barostat_section | 2 | runs all 20 steps, E_pot = -0.170199819 | runs all 20 steps, E_pot = -0.170199819 | yes |

Counts (runs = cases x MPI ranks):

| inputs | the current CP2K master | this pull request | same energy | runs |
|---|---|---|---|---|
| all other inputs | runs all steps | runs all steps | yes | 56 |
| no section, ensemble with barostat | stops inside MD step 1 | stops at the start, before any MD step | - | 40 |

How the runs without the section end with the current CP2K master:

| end of the run | runs |
|---|---|
| stops inside MD step 1: "An invalid set of cell vectors was specified. The cell volume is too small" | 24 |
| stops inside MD step 1: "Potential energy is an abnormal value (NaN/Inf)." | 8 |
| stops inside MD step 1: "Cholesky decompose failed: the matrix is not positive definite or ill-conditioned." | 4 |
| stops inside MD step 1: "CPASSERT failed" | 2 |
| stops inside MD step 1: "Error in diagonalisation" | 2 |
