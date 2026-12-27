#!/usr/bin/env bash
docker run --name delta_quickstart --rm -it -p 127.0.0.1:8888-8889:8888-8889 -v "$(cd "$(dirname "$0")" && pwd)/work:/opt/spark/work-dir/my_work" delta_quickstart
