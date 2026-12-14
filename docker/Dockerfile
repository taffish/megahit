# Debian 12 contains the original compiler family used by this package.
# Both stages use the same multi-architecture base and distribution ABI.
# On a registry failure, verify its platform index and TLS before retrying.
FROM debian:12-slim@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e AS build

ARG MEGAHIT_VERSION=1.2.10
ARG MEGAHIT_SOURCE_SHA256=9b197166bea1df7b75c755b4864009e7e0b6f7cda958a43ba53f26307c414b00

# Use distribution packages, not a claim of a fully frozen apt snapshot.
RUN set -eu; \
    apt-get -o Acquire::Retries=5 update; \
    DEBIAN_FRONTEND=noninteractive apt-get -o Acquire::Retries=5 install -y --no-install-recommends \
        build-essential ca-certificates cmake curl gzip zlib1g-dev; \
    rm -rf /var/lib/apt/lists/*

WORKDIR /tmp/build
# Release 1.2.10 has no v prefix. r20261126 is its runtime label.
# Review the exact tag and commit 0efc70c0af8d6bdd3b47cd320cb5dba5b251302d
# if the archive moves. Restore only verified bytes; do not auto-update the
# checksum. Review licensing and both architectures before changing pins.
RUN set -eu; \
    curl --retry 5 --retry-delay 2 --retry-all-errors -fsSL \
      "https://codeload.github.com/voutcn/megahit/tar.gz/refs/tags/${MEGAHIT_VERSION}" -o source.tar.gz; \
    echo "${MEGAHIT_SOURCE_SHA256}  source.tar.gz" | sha256sum -c -; \
    mkdir upstream; \
    tar -xzf source.tar.gz --strip-components=1 -C upstream

# The upstream CMake project now gates x86 flags. Compile the three cores
# without the old backports. Bound concurrency even on high-core builders.
RUN set -eu; \
    cmake -S upstream -B build -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/opt/megahit; \
    cmake --build build --parallel 3; \
    cmake --install build; \
    install -d -m 0755 /opt/megahit/share/doc/megahit /opt/megahit/share/licenses/megahit; \
    install -m 0644 upstream/README.md upstream/CHANGELOG.md upstream/LICENSE /opt/megahit/share/doc/megahit/; \
    install -m 0644 upstream/LICENSE /opt/megahit/share/licenses/megahit/LICENSE; \
    install -m 0644 source.tar.gz "/opt/megahit/share/doc/megahit/megahit-${MEGAHIT_VERSION}.tar.gz"

# The installed Python driver is copied verbatim by CMake. Apply only the
# published I/O changes after compilation. No changes to the native cores.
COPY docker/megahit-1.2.10-io.patch /tmp/build/io.patch
RUN set -eu; \
    driver=/opt/megahit/bin/megahit; \
    cmp upstream/src/megahit "$driver"; \
    patch --batch --forward --fuzz=0 "$driver" io.patch; \
    echo "a611d4a2e437f6b4f940ecdcc2f16e5968bb3f6bf457f9741e05acfd588cac61  $driver" | sha256sum -c -; \
    install -m 0644 io.patch /opt/megahit/share/doc/megahit/megahit-1.2.10-io.patch

FROM debian:12-slim@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e AS runtime

RUN set -eu; \
    apt-get -o Acquire::Retries=5 update; \
    DEBIAN_FRONTEND=noninteractive apt-get -o Acquire::Retries=5 install -y --no-install-recommends \
        bash bzip2 ca-certificates coreutils gzip libgcc-s1 libgomp1 libstdc++6 procps python3 zlib1g; \
    rm -rf /var/lib/apt/lists/*; \
    install -d -m 0755 /opt/megahit

COPY --from=build /opt/megahit/ /opt/megahit/
ENV PATH=/opt/megahit/bin:$PATH \
    PYTHONDONTWRITEBYTECODE=1 \
    TAFFISH_ENV=TAFFISH \
    TAFFISH_NAME=megahit
WORKDIR /tmp

# Only installation and loader checks belong here. File and behavioral
# checks run against the resulting image, including each native backend.
RUN set -eu; \
    for exe in megahit megahit_core megahit_core_popcnt megahit_core_no_hw_accel megahit_toolkit; do \
        command -v "$exe"; \
    done; \
    megahit --version; \
    megahit_toolkit dumpversion

FROM runtime
COPY docker/smoke.py /opt/megahit/smoke.py
RUN set -eu; \
    chmod 0644 /opt/megahit/smoke.py; \
    python3 -IB -c 'from pathlib import Path; p=Path("/opt/megahit/smoke.py"); compile(p.read_bytes(), str(p), "exec")'
