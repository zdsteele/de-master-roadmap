# The book's image = the official Delta Lake quickstart image (github.com/delta-io/delta-docker, Docker Hub deltaio/delta-docker).
# We use the prebuilt Hub image and add ONE thing: pandas. The book's Chapter 2 code does `import pandas`, but the quickstart
# image doesn't ship it (the repo's own version table lists Pandas as "x"). Everything else - entrypoint, user, work dir - is inherited.
ARG TAG=4.0.1
FROM deltaio/delta-docker:${TAG}
USER root
RUN pip install --quiet --no-cache-dir pandas
USER NBuser
