# Atlas skill-comply sandbox image

This image is for controlled, isolated fixture runs of the remediated skill-comply runner. It does not activate or install the Atlas skill catalog.

## Supply-chain pins

- Dockerfile frontend: docker/dockerfile:1@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183
- Python base: python:3.12-slim-bookworm@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2
- Claude Code: 2.1.358, downloaded from the official Anthropic release endpoint.
- Claude binary verification: signed release manifest, verified against Anthropic signing-key fingerprint 31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE, then binary SHA-256 checked during build.
- Python dependency: PyYAML 6.0.3, installed with a wheel hash from requirements.lock.
- Debian packages are version-pinned in the Dockerfile; transitive OS package resolution still follows the signed Debian Bookworm repositories at build time.

The runtime image does not contain Node.js, npm, GnuPG, or curl. Claude Code is installed as the standalone native binary. Auto-updates and manual updates are disabled so the image remains version-pinned.

## Build (Windows PowerShell)

From the repository root:

    docker build --pull=false --platform linux/amd64 --build-arg CLAUDE_CODE_VERSION=2.1.358 -t atlas/skill-comply:2.1.358 -f docker/skill-comply/Dockerfile docker/skill-comply

Do not change the base digest or Claude version without reviewing the new release manifest, signature, binary checksum, and dependency locks.

## Offline fixture validation

Run:

    .\docker\skill-comply\test-image.ps1

The fixture test uses --network none, no API key, a read-only root filesystem, a temporary writable workspace, a non-root UID/GID, no Linux capabilities, no-new-privileges, and bounded CPU/memory/PIDs. It checks only the CLI version, Python YAML import, workspace write access, and read-only root behavior. It does not invoke an agent or execute a skill.

## Configure the local image pin

The runner accepts a registry digest reference or a local immutable Docker image ID. To pin the image built on this machine:

    $env:SKILL_COMPLY_SANDBOX_IMAGE = (docker image inspect --format '{{.Id}}' atlas/skill-comply:2.1.358)

The returned sha256 image ID is passed to Docker with --pull=never. Do not configure the mutable tag as the runner image reference.

## Runtime controls

The Atlas runner separately applies --pull=never, --network bridge, --read-only, a bounded /tmp tmpfs, --cap-drop=ALL, no-new-privileges, PID/memory/CPU limits, UID/GID 10001, and one writable workspace bind mount.

Bridge networking permits outbound network access. It is not an egress allowlist. For actual model-backed scenarios, enforce outbound policy outside the container (for example, a host firewall or controlled proxy) and inject an API key only for an explicitly approved test. Never mount home directories, credentials folders, the Docker socket, or the host root.

## Scope boundary

A successful image build and offline fixture test do not constitute a security certification. No imported skill is activated by this image. Do not use this image for unreviewed workloads or production data.
