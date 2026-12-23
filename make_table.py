#!/usr/bin/env python3
"""Collect how every case ends, for both CP2K builds and 1 and 2 MPI ranks. Writes table_all_cases.md.

A run either reaches its last MD step (the table gives the potential energy of that step in Hartree, as
printed in the .ener file) or stops with an error message (the table gives the message and whether it came
before the first energy was printed or after step 0, i.e. inside the first MD step).
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
BUILDS = [("current_master", "the current CP2K master"), ("this_pull_request", "this pull request")]
RANKS = [1, 2]
FIGURE_WIDTH = 10  # columns of the stick figure at the left of CP2K's error box


def energy_file_rows(path):
    if not os.path.exists(path):
        return []
    return [line.split() for line in open(path) if line.strip() and not line.startswith("#")]


def abort_message(output):
    """text of the first [ABORT] box of a CP2K output, without the source file name at its end"""
    lines = output.split("\n")
    for i, line in enumerate(lines):
        if "[ABORT]" in line:
            words = []
            for box_line in lines[i:]:
                if set(box_line.strip()) <= {"*"}:
                    break
                words += box_line[FIGURE_WIDTH:].rstrip().rstrip("*").split()
            if words and re.fullmatch(r"\S+\.F:\d+", words[-1]):
                words = words[:-1]
            return " ".join(words)
    return None


def run_result(build, nranks, case, nsteps):
    """(short text, last potential energy or None)"""
    folder = os.path.join(HERE, "runs", f"{build}_n{nranks}")
    out_file = os.path.join(folder, case + ".out")
    if not os.path.exists(out_file):
        return "NOT RUN", None
    output = open(out_file, errors="replace").read()
    rows = energy_file_rows(os.path.join(folder, case + "-1.ener"))
    message = abort_message(output)
    if message is not None:
        where = "inside MD step 1" if rows else "at the start, before any MD step"
        return f"stops {where}: \"{message}\"", None
    if rows and int(rows[-1][0]) == nsteps and "PROGRAM ENDED" in output:
        return f"runs all {nsteps} steps, E_pot = {rows[-1][4]}", rows[-1][4]
    return "ENDS WITHOUT MESSAGE", None


def how_it_ends(result_text):
    """the result without the error message, the number of steps and the energy"""
    return "runs all steps" if result_text.startswith("runs all") else result_text.split(":")[0]


def steps_of_case(case):
    text = open(os.path.join(HERE, "inputs", case + ".inp")).read()
    return int(re.search(r"^\s*STEPS\s+(\d+)", text, re.M).group(1))


def main():
    cases = open(os.path.join(HERE, "cases.txt")).read().split()
    lines = ["| case | MPI ranks | " + " | ".join(label for _, label in BUILDS) + " | same energy |", "|---|---|---|---|---|"]
    counts = {}
    messages = {}
    for case in cases:
        system, ensemble, barostat = case.split("-")
        group = ("no section, ensemble with barostat" if barostat == "no_barostat_section"
                 and ensemble.startswith("NP") else "all other inputs")
        for nranks in RANKS:
            results = [run_result(build, nranks, case, steps_of_case(case)) for build, _ in BUILDS]
            same = "-"
            if results[0][1] is not None or results[1][1] is not None:
                same = "yes" if results[0][1] == results[1][1] else "NO"
            lines.append(f"| {case} | {nranks} | {results[0][0]} | {results[1][0]} | {same} |")
            key = (group, how_it_ends(results[0][0]), how_it_ends(results[1][0]), same)
            counts[key] = counts.get(key, 0) + 1
            if group.startswith("no section"):
                messages[results[0][0]] = messages.get(results[0][0], 0) + 1
    summary = ["", "Counts (runs = cases x MPI ranks):", "",
               "| inputs | the current CP2K master | this pull request | same energy | runs |", "|---|---|---|---|---|"]
    for (group, master, pull_request, same), n in sorted(counts.items()):
        summary.append(f"| {group} | {master} | {pull_request} | {same} | {n} |")
    summary += ["", "How the runs without the section end with the current CP2K master:", "", "| end of the run | runs |", "|---|---|"]
    summary += [f"| {text} | {n} |" for text, n in sorted(messages.items(), key=lambda item: -item[1])]
    open(os.path.join(HERE, "table_all_cases.md"), "w").write("\n".join(lines + summary) + "\n")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
