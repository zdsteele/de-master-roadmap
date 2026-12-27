#!/usr/bin/env bash
docker run --name delta_quickstart --rm -it --entrypoint bash -v "$(cd "$(dirname "$0")" && pwd)/work:/opt/spark/work-dir/my_work" delta_quickstart
