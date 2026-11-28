#!/bin/bash

# stop an older copy of the executor (if any), then start it in the background
pkill -f "python3 executor.py" || true

cd "$HOME/executor"
nohup python3 executor.py 5000 > executor.log 2>&1 < /dev/null &
sleep 1
echo "executor started on $(hostname)"