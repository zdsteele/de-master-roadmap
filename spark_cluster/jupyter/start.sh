#!/bin/sh
# Copy the starter notebook once (never over your own work), then start Jupyter Lab.
mkdir -p /lab/notebooks/lessons /lab/notebooks/scratch      # lessons from the app; scratch/ is for your own work
cp -n /starter/*.ipynb /lab/notebooks/lessons/ 2>/dev/null
export PYTHONPATH="/opt/spark/python:$(ls /opt/spark/python/lib/py4j-*.zip):/opt/work"
# the app passes a token in; started by hand without one, make one up (it is printed in `docker compose logs jupyter`)
[ -n "$JUPYTER_TOKEN" ] || JUPYTER_TOKEN=$(python3 -c 'import secrets; print(secrets.token_hex(16))')
export JUPYTER_TOKEN
exec python3 -m jupyterlab --ip=0.0.0.0 --port=8888 --no-browser --ServerApp.root_dir=/lab
