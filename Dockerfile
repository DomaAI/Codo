# Codo in a container: always-on agents and messengers (codo host) on a server.
#   docker run -d --name codo -v codo-config:/home/codo/.config/doma ghcr.io/domaai/codo
#   docker exec -it codo codo login
FROM python:3.15-slim

ARG VERSION=dev
LABEL org.opencontainers.image.title="Codo" \
      org.opencontainers.image.description="AI agent in the terminal: bots and always-on agents" \
      org.opencontainers.image.source="https://github.com/DomaAI/Codo" \
      org.opencontainers.image.url="https://github.com/DomaAI/Codo" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.vendor="MADD" \
      org.opencontainers.image.version="${VERSION}"

# git and ripgrep are what codo doctor recommends; tini forwards signals and reaps agent processes.
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates git ripgrep tini \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --create-home --uid 1000 --shell /bin/bash codo \
    && mkdir -p /home/codo/.config/doma /work \
    && chown -R codo:codo /home/codo /work

COPY --chmod=755 codo /usr/local/bin/codo

# The image is updated by pulling a new tag, not by codo update.
ENV CODO_NO_AUTO_UPDATE=1 \
    CODO_LANG=en \
    PYTHONUNBUFFERED=1

USER codo
WORKDIR /work
VOLUME ["/home/codo/.config/doma"]

ENTRYPOINT ["/usr/bin/tini", "--", "codo"]
CMD ["host", "run"]
