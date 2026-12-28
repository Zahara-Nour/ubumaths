#!/bin/bash
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../.."
export L=${TMPDIR:-/tmp}/logs-continuite; mkdir -p $L
for g in "$@"; do ls scripts/questions/tspe-objectifs-continuite-$g/*.json; done | xargs -P 5 -n 1 $D/un.sh | sort -k2
