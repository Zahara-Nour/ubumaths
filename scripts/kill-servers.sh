#!/bin/bash

# Kill all project servers running on specific ports
# Ports: 5173 (David), 5174 à 5180 (sessions et worktrees), 54321 (Supabase local)

echo "🔍 Checking for running servers..."

PORTS=(5173 5174 5175 5176 5177 5178 5179 5180 54321)
KILLED=0

for PORT in "${PORTS[@]}"; do
  PIDS=$(lsof -ti:$PORT 2>/dev/null)
  if [ -n "$PIDS" ]; then
    echo "  ⚠️  Port $PORT in use (PIDs: $PIDS)"
    kill -9 $PIDS 2>/dev/null
    KILLED=$((KILLED + 1))
  fi
done

if [ $KILLED -eq 0 ]; then
  echo "✅ No servers running (ports ${PORTS[*]})"
else
  echo "✅ Killed $KILLED server(s) on ports: ${PORTS[*]}"
fi
