# Approved cached digest required. No network fetch or dependency installation in this recipe.
ARG BASE_IMAGE
FROM ${BASE_IMAGE}
WORKDIR /site
COPY --chown=65534:65534 site/ /site/
COPY --chown=65534:65534 serve.py /opt/proposethat/serve.py
USER 65534:65534
EXPOSE 8080
ENTRYPOINT ["python3","-I","/opt/proposethat/serve.py","--directory","/site","--bind","0.0.0.0","--port","8080"]
