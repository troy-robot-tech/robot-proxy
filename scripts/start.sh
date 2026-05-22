#!/bin/bash
dir=$(dirname "$0")
grpc_port=${1:-33051}
python "$dir"/grpc_main.py --port ${grpc_port} &

# Wait for any process to exit
wait -n

# Exit with status of process that exited first
exit $?
