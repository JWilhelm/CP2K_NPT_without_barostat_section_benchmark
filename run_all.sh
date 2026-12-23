#!/bin/bash
# Run all cases of cases.txt in a fresh run folder.
# usage: run_all.sh <cp2k.psmp> <run folder> <MPI ranks per run> <runs at the same time>
BIN=$1; RUN=$2; NRANKS=$3; NPARALLEL=$4
HERE=$(cd "$(dirname "$0")"; pwd)
mkdir -p "$RUN" || exit 1
cp "$HERE"/inputs/*.inp "$RUN"/ && cd "$RUN" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 BIN NRANKS
run_case() {
  nice -n 10 mpirun --bind-to none -n $NRANKS $BIN -i ${1}.inp -o ${1}.out > ${1}.stdout 2>&1
  rm -f ${1}.inp ${1}-RESTART.wfn*   # the inputs are in inputs/; no wavefunction files in this folder
}
export -f run_case
xargs -P $NPARALLEL -I{} bash -c 'run_case {}' < "$HERE"/cases.txt
echo ALL_CASES_DONE
