# JupyterLab (default entrypoint of the image). Copy the http://127.0.0.1:8888/lab?token=... URL from the output into your browser.
docker run --name delta_quickstart --rm -it -p 127.0.0.1:8888-8889:8888-8889 -v "${PSScriptRoot}\work:/opt/spark/work-dir/my_work" delta_quickstart
