# taf-megahit

TAFFISH wrapper for [MEGAHIT](https://github.com/voutcn/megahit), an
ultra-fast and memory-efficient NGS assembler optimized for large and complex
metagenomes. It can also be used for generic short-read single-genome and
single-cell assembly use cases supported by upstream MEGAHIT.

This app packages upstream MEGAHIT `1.2.9` as a command-mode TAFFISH tool. The
upstream command reports `MEGAHIT v1.2.9` with `megahit --version`.

## Installation

Install from the public TAFFISH Hub index:

```sh
taf update
taf install megahit
```

Install the exact release:

```sh
taf install megahit 1.2.9-r1
```

For local testing before the app is published to the public index:

```sh
taf install --from .
```

## Usage

Show TAFFISH app help:

```sh
taf-megahit --help
```

Show the TAFFISH package version:

```sh
taf-megahit --version
```

Show upstream MEGAHIT help and version:

```sh
taf-megahit -- -h
taf-megahit -- --version
taf-megahit megahit -h
taf-megahit megahit --version
```

Assemble paired-end reads:

```sh
taf-megahit -1 sample_R1.fq.gz -2 sample_R2.fq.gz -o megahit_out -t 16
```

Assemble interleaved paired-end reads:

```sh
taf-megahit --12 interleaved.fq.gz -o megahit_out -t 16
```

Assemble single-end reads:

```sh
taf-megahit -r reads.fq.gz -o megahit_out -t 16
```

Combine multiple libraries:

```sh
taf-megahit -1 a_R1.fq.gz,b_R1.fq.gz -2 a_R2.fq.gz,b_R2.fq.gz -r se.fq.gz -o megahit_out -t 16
```

Run the official tiny test dataset:

```sh
taf-megahit --test -t 1 --keep-tmp-files -o test_out
```

Continue an interrupted run:

```sh
taf-megahit --continue -o megahit_out
```

Because this is a command-mode TAFFISH tool, the first non-option argument can
also be an executable inside the same container:

```sh
taf-megahit megahit_core dumpversion
taf-megahit megahit_toolkit readstat < megahit_out/final.contigs.fa
```

For the main MEGAHIT command, the concise option-leading form is usually the
most convenient:

```sh
taf-megahit -1 sample_R1.fq.gz -2 sample_R2.fq.gz -o megahit_out
```

## Outputs

MEGAHIT writes its results under the selected output directory. Common files
include:

```text
final.contigs.fa                 final assembled contigs
log                              run log
options.json                     normalized run options
checkpoints.txt                  checkpoint state for --continue
done                             completion marker
intermediate_contigs/            intermediate contigs when kept
tmp/                             temporary files when kept
```

To convert an intermediate contig file to FASTG, keep temporary files and call
the packaged toolkit command:

```sh
taf-megahit --test -t 1 --keep-tmp-files -o test_out
taf-megahit megahit_toolkit contig2fastg 59 test_out/intermediate_contigs/k59.contigs.fa > k59.fastg
```

## Package

```text
name: megahit
command: taf-megahit
version: 1.2.9-r1
kind: tool
image: ghcr.io/taffish/megahit:1.2.9-r1
upstream runtime version: MEGAHIT v1.2.9
```

The TAFFISH app repository is licensed as Apache-2.0. The packaged upstream
MEGAHIT software is GPL-3.0-or-later; the upstream license is copied into the
container under `/opt/megahit/share/licenses/megahit/LICENSE` and documented in
`taffish.toml` as `[upstream].license`.

## Container

The container image is built from `docker/Dockerfile`. It starts from
`debian:12-slim`, downloads the official upstream `v1.2.9` source archive,
verifies its SHA256 checksum, applies the MEGAHIT compatibility patches used by
the Bioconda recipe at commit `2c87038ab21bf28b3f1ae16de89a0520790d631e`, and
compiles MEGAHIT from source.

The final image includes:

```text
megahit
megahit_core
megahit_core_popcnt
megahit_core_no_hw_accel
megahit_toolkit
python3
gzip
bzip2
zlib/libgomp/libstdc++ runtime libraries
upstream README, CHANGELOG, LICENSE, and test_data
```

The image is built and validated for:

```text
linux/amd64
linux/arm64
```

## Boundaries

This app packages MEGAHIT itself and the small upstream test dataset. It does
not download reads, references, taxonomy databases, binning resources, assembly
QC tools, or annotation tools. Compose those steps with other TAFFISH apps or
workflow code as needed.

The public smoke test checks command presence, exact runtime version, help
surface, dynamic-library linkage, compressed-input support through upstream
`--test`, a tiny offline assembly path, and `megahit_toolkit contig2fastg`.
It does not validate biological assembly quality on real metagenomes or large
single-genome datasets.

## Upstream

- Source: <https://github.com/voutcn/megahit>
- Documentation: <https://github.com/voutcn/megahit/wiki>
- Release: <https://github.com/voutcn/megahit/releases/tag/v1.2.9>
- Download: <https://github.com/voutcn/megahit/archive/refs/tags/v1.2.9.tar.gz>
- License: GPL-3.0-or-later
- Citation: Li et al. 2015; Li et al. 2016
- DOI: `10.1093/bioinformatics/btv033`
- DOI: `10.1016/j.ymeth.2016.02.020`
- PMID: `25609793`
