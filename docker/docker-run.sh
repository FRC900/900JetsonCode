#!/bin/bash

set -e

CODE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/900JetsonCode"

docker run "$@" -it --net=host -v /tmp/.X11-unix:/tmp/.X11-unix \
  -u "$(id -u):$(id -g)" \
  -v "$CODE_DIR":/home/ubuntu/900JetsonCode \
  -w /home/ubuntu/900JetsonCode \
  --name jetson-dev \
  -e DISPLAY=$DISPLAY -e NVIDIA_DRIVER_CAPABILITIES=all --privileged --user ubuntu frc900/jetson-2026:latest /bin/bash
