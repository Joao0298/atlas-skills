# syntax=docker/dockerfile:1@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183
FROM python:3.12-slim-bookworm@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2 AS claude-build
ARG CLAUDE_CODE_VERSION=2.1.358
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates=20250419~deb12u2 curl=7.88.1-10+deb12u15 gnupg=2.2.40-1.1+deb12u2 && rm -rf /var/lib/apt/lists/*
RUN set -eux; \
    release="https://downloads.claude.ai/claude-code-releases/${CLAUDE_CODE_VERSION}"; \
    curl -fsSL https://downloads.claude.ai/keys/claude-code.asc -o /tmp/claude-code.asc; \
    curl -fsSL "${release}/manifest.json" -o /tmp/manifest.json; \
    curl -fsSL "${release}/manifest.json.sig" -o /tmp/manifest.json.sig; \
    gpg --batch --import /tmp/claude-code.asc; \
    fingerprint="$(gpg --batch --with-colons --fingerprint security@anthropic.com | awk -F: '$1 == "fpr" { print $10; exit }')"; \
    test "$fingerprint" = "31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE"; \
    gpg --batch --verify /tmp/manifest.json.sig /tmp/manifest.json; \
    test "$(python -c 'import json; print(json.load(open("/tmp/manifest.json"))["version"])')" = "${CLAUDE_CODE_VERSION}"; \
    curl -fsSL "${release}/linux-x64/claude" -o /usr/local/bin/claude; \
    expected="$(python -c 'import json; print(json.load(open("/tmp/manifest.json"))["platforms"]["linux-x64"]["checksum"])')"; \
    printf '%s  %s\n' "$expected" /usr/local/bin/claude | sha256sum --check --status; \
    chmod 0555 /usr/local/bin/claude; \
    /usr/local/bin/claude --version | grep -F "${CLAUDE_CODE_VERSION}"
COPY requirements.lock /tmp/requirements.lock
RUN python -m pip install --no-cache-dir --no-deps --only-binary=:all: --require-hashes --target /opt/python-deps -r /tmp/requirements.lock

FROM python:3.12-slim-bookworm@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2 AS final
RUN apt-get update && apt-get install -y --no-install-recommends bash=5.2.15-2+b13 ca-certificates=20250419~deb12u2 && rm -rf /var/lib/apt/lists/* && groupadd --gid 10001 atlas && useradd --uid 10001 --gid 10001 --no-create-home --home-dir /tmp --shell /usr/sbin/nologin atlas && mkdir -p /workspace && chown 10001:10001 /workspace
COPY --from=claude-build --chmod=0555 /usr/local/bin/claude /usr/local/bin/claude
COPY --from=claude-build /opt/python-deps/ /usr/local/lib/python3.12/site-packages/
ENV HOME=/tmp DISABLE_UPDATES=1 DISABLE_AUTOUPDATER=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /workspace
USER 10001:10001
CMD ["claude"]
