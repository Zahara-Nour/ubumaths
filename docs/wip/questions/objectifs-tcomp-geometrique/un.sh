#!/bin/bash
n=$(basename "$1" .json); node_modules/.bin/tsx scripts/question-specs.ts --file "$1" --instances 40 --apercu 40 > "$LOGS/$n.log" 2>&1; echo "$? $n"
