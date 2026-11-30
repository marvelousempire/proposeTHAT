# Build only after source/dependency audit and approval of digest-pinned base.
ARG BASE_IMAGE
FROM ${BASE_IMAGE}
WORKDIR /site
COPY --chown=65534:65534 site/ /site/
USER 65534:65534
EXPOSE 8080
ENTRYPOINT ["python3","-I","-m","http.server","8080","--bind","0.0.0.0","--directory","/site"]
