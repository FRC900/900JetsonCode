#!/bin/bash

set -e

CODE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/900JetsonCode"

docker run "$@" -it --net=host -v  /tmp/.X11-unix:/tmp/.X11-unix \
 -v $HOME/900RobotCode:/home/ubuntu/.900RobotCode.readonly \
 -v $HOME/tensorflow_workspace:/home/ubuntu/.tensorflow_workspace.readonly \
 --ipc=host \
 --shm-size=8G \
 -e DISPLAY=host.docker.internal:0 -e NVIDIA_DRIVER_CAPABILITIES=all --privileged --user ubuntu giragon6/jetson-zebros-2026-temp:latest /bin/bash
