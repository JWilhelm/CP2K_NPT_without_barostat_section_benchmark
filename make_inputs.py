#!/usr/bin/env python3
"""Write all inputs of the test set "constant pressure MD without a BAROSTAT section" into inputs/
and the list of cases into cases.txt.

Case name: <system>-<ensemble>-<barostat>, with <barostat> one of
  no_barostat_section      the MD section has no &BAROSTAT section
  empty_barostat_section   &BAROSTAT / &END BAROSTAT without keywords (all keywords have defaults)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.join(HERE, "force_eval_templates")

# system: template, number of MD steps, time step in fs, temperature in K
SYSTEMS = {
    "water": ("water_fist.inc", 20, 0.5, 300.0),
    "argon": ("argon_fist.inc", 20, 5.0, 298.0),
    "uo2": ("uo2_core_shell_fist.inc", 10, 0.5, 300.0),
    "waterxtb": ("water_xtb.inc", 5, 0.5, 300.0),
    "argonshock": ("argon_shock_fist.inc", 10, 1.0, 20.0),
}
ENSEMBLES_WITH_BAROSTAT = ["NPT_I", "NPT_F", "NPT_IA", "NPE_I", "NPE_F"]
ENSEMBLES_WITH_THERMOSTAT = ["NVT", "NPT_I", "NPT_F", "NPT_IA"]
MSST_SECTION = ["&MSST", "  CMASS 6876495.93450422771", "  PRESSURE -1030.", "  V_SHOCK 2800.", "&END MSST"]
BAROSTAT_SECTION = {"no_barostat_section": [], "empty_barostat_section": ["&BAROSTAT", "&END BAROSTAT"]}


def force_eval(system):
    text = open(os.path.join(TEMPLATES, SYSTEMS[system][0])).read()
    if "STRESS_TENSOR ANALYTICAL" not in text:
        text = text.replace("&FORCE_EVAL\n", "&FORCE_EVAL\n  STRESS_TENSOR ANALYTICAL\n", 1)
    return text


def cases():
    """(system, ensemble, barostat)"""
    out = []
    # A: the five ensembles with a barostat, four systems, with and without the section
    for system in ["water", "argon", "uo2", "waterxtb"]:
        for ensemble in ENSEMBLES_WITH_BAROSTAT:
            for barostat in ["no_barostat_section", "empty_barostat_section"]:
                out.append((system, ensemble, barostat))
    # B: ensembles that must keep running without the section
    for barostat in ["no_barostat_section", "empty_barostat_section"]:
        out.append(("argonshock", "MSST", barostat))
        out.append(("argonshock", "MSST_DAMPED", barostat))
    for system in ["water", "argon"]:
        for ensemble in ["NVE", "NVT"]:
            out.append((system, ensemble, "no_barostat_section"))
    return out


def write_case(folder, system, ensemble, barostat):
    name = f"{system}-{ensemble}-{barostat}"
    _, nsteps, timestep, temperature = SYSTEMS[system]
    md_sections = []
    if ensemble in ENSEMBLES_WITH_THERMOSTAT:
        md_sections += ["&THERMOSTAT", "&END THERMOSTAT"]
    if ensemble.startswith("MSST"):
        md_sections += MSST_SECTION
    md_sections += BAROSTAT_SECTION[barostat]
    text = f"""&GLOBAL
  PRINT_LEVEL LOW
  PROJECT {name}
  RUN_TYPE MD
&END GLOBAL
&MOTION
  &MD
    ENSEMBLE {ensemble}
    STEPS {nsteps}
    TEMPERATURE {temperature}
    TIMESTEP {timestep}
{"".join("    " + line + chr(10) for line in md_sections)}  &END MD
  &PRINT
    &RESTART OFF
    &END RESTART
    &RESTART_HISTORY OFF
    &END RESTART_HISTORY
    &TRAJECTORY OFF
    &END TRAJECTORY
  &END PRINT
&END MOTION
{force_eval(system)}"""
    open(os.path.join(folder, name + ".inp"), "w").write(text)
    return name


if __name__ == "__main__":
    folder = os.path.join(HERE, "inputs")
    os.makedirs(folder, exist_ok=True)
    names = [write_case(folder, *case) for case in cases()]
    assert len(names) == len(set(names))
    open(os.path.join(HERE, "cases.txt"), "w").write("\n".join(names) + "\n")
    print(len(names), "cases")
