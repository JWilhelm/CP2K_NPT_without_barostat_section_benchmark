#!/bin/bash
# Run the whole test set with both CP2K builds on 1 and 2 MPI ranks, at most 6 cores at the same time.
# usage: run_both_builds.sh <cp2k.psmp of the current CP2K master> <cp2k.psmp of the pull request>
HERE=$(cd "$(dirname "$0")"; pwd)
"$HERE"/run_all.sh "$1" "$HERE"/runs/current_master_n1 1 6
"$HERE"/run_all.sh "$2" "$HERE"/runs/this_pull_request_n1 1 6
"$HERE"/run_all.sh "$1" "$HERE"/runs/current_master_n2 2 3
"$HERE"/run_all.sh "$2" "$HERE"/runs/this_pull_request_n2 2 3
echo BOTH_BUILDS_DONE
