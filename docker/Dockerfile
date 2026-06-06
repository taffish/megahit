ARG MEGAHIT_VERSION=1.2.9
ARG MEGAHIT_SOURCE_SHA256=09026eb07cc4e2d24f58b0a13f7a826ae8bb73da735a47cb1cbe6e4693118852
ARG BIOCONDA_RECIPES_COMMIT=2c87038ab21bf28b3f1ae16de89a0520790d631e
ARG BIOCONDA_MASTER_PATCH_SHA256=b124b8d834282a4edf65c8661066b34ee7ae43b65990271f85c018c5545b367d
ARG BIOCONDA_AARCH64_PATCH_SHA256=f61e52de034080bc99b414e6f966da4aa6c0845ad3d02b705bb99bab71a3bbfc
ARG BIOCONDA_GCC13_PATCH_SHA256=ee86d34bb41f51f76533804dcca7c942466e59cab745cfb2d836bb21400f0461
ARG DEBIAN_MIRROR=http://deb.debian.org/debian
ARG DEBIAN_SECURITY_MIRROR=http://deb.debian.org/debian-security

FROM debian:12-slim AS builder

ARG MEGAHIT_VERSION
ARG MEGAHIT_SOURCE_SHA256
ARG BIOCONDA_RECIPES_COMMIT
ARG BIOCONDA_MASTER_PATCH_SHA256
ARG BIOCONDA_AARCH64_PATCH_SHA256
ARG BIOCONDA_GCC13_PATCH_SHA256
ARG DEBIAN_MIRROR
ARG DEBIAN_SECURITY_MIRROR

ENV DEBIAN_FRONTEND=noninteractive

RUN set -eux; \
    sed -i \
      -e "s|http://deb.debian.org/debian-security|${DEBIAN_SECURITY_MIRROR}|g" \
      -e "s|http://deb.debian.org/debian|${DEBIAN_MIRROR}|g" \
      /etc/apt/sources.list.d/debian.sources; \
    for attempt in 1 2 3 4 5 6; do \
      if apt-get -o Acquire::Retries=3 update \
       && apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
            build-essential \
            ca-certificates \
            cmake \
            curl \
            gzip \
            bzip2 \
            patch \
            python3 \
            zlib1g-dev; then \
        break; \
      fi; \
      if [ "$attempt" = "6" ]; then exit 1; fi; \
      apt-get clean; \
      rm -rf /var/lib/apt/lists/*; \
      sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*

WORKDIR /tmp/build/megahit

RUN set -eux; \
    curl --retry 5 --retry-delay 2 --retry-all-errors -fsSL \
      "https://github.com/voutcn/megahit/archive/refs/tags/v${MEGAHIT_VERSION}.tar.gz" \
      -o megahit.tar.gz; \
    echo "${MEGAHIT_SOURCE_SHA256}  megahit.tar.gz" | sha256sum -c -; \
    tar -xzf megahit.tar.gz --strip-components=1; \
    curl --retry 5 --retry-delay 2 --retry-all-errors -fsSL \
      "https://raw.githubusercontent.com/bioconda/bioconda-recipes/${BIOCONDA_RECIPES_COMMIT}/recipes/megahit/0001-master.patch" \
      -o 0001-master.patch; \
    echo "${BIOCONDA_MASTER_PATCH_SHA256}  0001-master.patch" | sha256sum -c -; \
    patch -p1 < 0001-master.patch; \
    curl --retry 5 --retry-delay 2 --retry-all-errors -fsSL \
      "https://raw.githubusercontent.com/bioconda/bioconda-recipes/${BIOCONDA_RECIPES_COMMIT}/recipes/megahit/linux-aarch64-support-pr-368.patch" \
      -o linux-aarch64-support-pr-368.patch; \
    echo "${BIOCONDA_AARCH64_PATCH_SHA256}  linux-aarch64-support-pr-368.patch" | sha256sum -c -; \
    patch -p1 < linux-aarch64-support-pr-368.patch; \
    curl --retry 5 --retry-delay 2 --retry-all-errors -fsSL \
      "https://raw.githubusercontent.com/bioconda/bioconda-recipes/${BIOCONDA_RECIPES_COMMIT}/recipes/megahit/gcc-13-support-pr-366.patch" \
      -o gcc-13-support-pr-366.patch; \
    echo "${BIOCONDA_GCC13_PATCH_SHA256}  gcc-13-support-pr-366.patch" | sha256sum -c -; \
    patch -p1 < gcc-13-support-pr-366.patch; \
    cmake -S . -B build \
      -DCMAKE_BUILD_TYPE=Release \
      -DCMAKE_INSTALL_PREFIX=/opt/megahit \
      -Wno-dev; \
    cmake --build build -j"$(nproc)"; \
    cmake --install build; \
    mkdir -p /opt/megahit/share/doc/megahit /opt/megahit/share/licenses/megahit; \
    install -m 0644 README.md CHANGELOG.md /opt/megahit/share/doc/megahit/; \
    install -m 0644 LICENSE /opt/megahit/share/doc/megahit/LICENSE; \
    install -m 0644 LICENSE /opt/megahit/share/licenses/megahit/LICENSE; \
    PATH="/opt/megahit/bin:${PATH}" megahit --version 2>&1 | grep -Fx "MEGAHIT v${MEGAHIT_VERSION}" >/dev/null; \
    PATH="/opt/megahit/bin:${PATH}" megahit -h 2>&1 | grep -F "Usage:" >/dev/null; \
    tmp="$(mktemp -d)"; \
    cd "$tmp"; \
    PATH="/opt/megahit/bin:${PATH}" megahit --test -t 1 --k-list 21,29,39,59 --keep-tmp-files -o out > run.log 2>&1; \
    test -s out/final.contigs.fa; \
    grep -F "ALL DONE" out/log >/dev/null; \
    PATH="/opt/megahit/bin:${PATH}" megahit_toolkit contig2fastg 59 out/intermediate_contigs/k59.contigs.fa > k59.fastg; \
    test -s k59.fastg; \
    cd /; \
    rm -rf "$tmp"

FROM debian:12-slim

ARG MEGAHIT_VERSION
ARG DEBIAN_MIRROR
ARG DEBIAN_SECURITY_MIRROR

ENV DEBIAN_FRONTEND=noninteractive

RUN set -eux; \
    sed -i \
      -e "s|http://deb.debian.org/debian-security|${DEBIAN_SECURITY_MIRROR}|g" \
      -e "s|http://deb.debian.org/debian|${DEBIAN_MIRROR}|g" \
      /etc/apt/sources.list.d/debian.sources; \
    for attempt in 1 2 3 4 5 6; do \
      if apt-get -o Acquire::Retries=3 update \
       && apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
            bash \
            bzip2 \
            ca-certificates \
            gzip \
            libgcc-s1 \
            libgomp1 \
            libstdc++6 \
            python3 \
            zlib1g; then \
        break; \
      fi; \
      if [ "$attempt" = "6" ]; then exit 1; fi; \
      apt-get clean; \
      rm -rf /var/lib/apt/lists/*; \
      sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*

COPY --from=builder /opt/megahit /opt/megahit

ENV PATH=/opt/megahit/bin:$PATH

RUN set -eux; \
    megahit --version 2>&1 | grep -Fx "MEGAHIT v${MEGAHIT_VERSION}" >/dev/null; \
    megahit_core dumpversion | grep -Fx "v${MEGAHIT_VERSION}" >/dev/null; \
    megahit -h 2>&1 | grep -F "Usage:" >/dev/null; \
    for x in megahit_core megahit_core_popcnt megahit_core_no_hw_accel; do \
      command -v "$x" >/dev/null; \
      ! ldd "$(command -v "$x")" 2>&1 | grep -F "not found" >/dev/null; \
    done

RUN set -eux; \
    tmp="$(mktemp -d)"; \
    cd "$tmp"; \
    megahit --test -t 1 --k-list 21,29,39,59 --keep-tmp-files -o out > run.log 2>&1; \
    test -s out/final.contigs.fa; \
    grep -F "ALL DONE" out/log >/dev/null; \
    megahit_toolkit contig2fastg 59 out/intermediate_contigs/k59.contigs.fa > k59.fastg; \
    test -s k59.fastg; \
    cd /; \
    rm -rf "$tmp"

WORKDIR /root

ENV TAFFISH_ENV=TAFFISH
ENV TAFFISH_NAME=megahit
