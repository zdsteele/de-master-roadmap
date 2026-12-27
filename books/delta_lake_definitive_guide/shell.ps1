# The book's command (ch.2): bash shell inside the delta_quickstart image. Your ./work folder appears at /opt/spark/work-dir/my_work
docker run --name delta_quickstart --rm -it --entrypoint bash -v "${PSScriptRoot}\work:/opt/spark/work-dir/my_work" delta_quickstart
