taf-megahit 1.2.9-r1

TAFFISH wrapper for MEGAHIT, an ultra-fast, memory-efficient de novo
assembler optimized for large and complex metagenomes from short reads.

Usage:
  taf-megahit [TAF-APP-OPTION]
  taf-megahit [MEGAHIT-OPTION]...
  taf-megahit [IN-CONTAINER-COMMAND] [ARGS...]

TAF app options:
  -h, --help       Show this help text
  -v, --version    Show package and command version
  --compile        Print generated shell code instead of running it
  --               Stop parsing TAFFISH wrapper options

Default upstream command:
  megahit

Upstream help and version:
  taf-megahit -- -h
  taf-megahit -- --version
  taf-megahit megahit -h
  taf-megahit megahit --version

Common workflows:
  taf-megahit -1 sample_R1.fq.gz -2 sample_R2.fq.gz -o megahit_out -t 16
  taf-megahit --12 interleaved.fq.gz -o megahit_out -t 16
  taf-megahit -r reads.fq.gz -o megahit_out -t 16
  taf-megahit -1 a_R1.fq.gz,b_R1.fq.gz -2 a_R2.fq.gz,b_R2.fq.gz -r se.fq.gz -o out
  taf-megahit --test -t 1 --keep-tmp-files -o test_out
  taf-megahit --continue -o megahit_out

Common MEGAHIT options:
  -1 FILES                  Comma-separated paired-end read 1 FASTA/FASTQ files
  -2 FILES                  Comma-separated paired-end read 2 FASTA/FASTQ files
  --12 FILES                Comma-separated interleaved paired-end files
  -r, --read FILES          Comma-separated single-end files
  -o, --out-dir DIR         Output directory
  -t, --num-cpu-threads N   Worker threads
  -m, --memory VALUE        Memory limit; 0-1 means fraction of available memory
  --k-list LIST             Explicit odd k-mer sizes, comma-separated
  --k-min N --k-max N       Set k-mer range
  --k-step N                Even k-mer increment
  --min-count N             Minimum k+1-mer multiplicity
  --presets NAME            meta-sensitive or meta-large
  --kmin-1pass              Build k_min succinct de Bruijn graph in one pass
  --continue                Continue from the last checkpoint in -o
  --force                   Allow overwriting an existing output directory
  --keep-tmp-files          Keep intermediate files
  --tmp-dir DIR             Parent directory for temporary files
  --no-hw-accel             Use the no-POPCNT/no-BMI2 core

Packaged commands:
  megahit
  megahit_core
  megahit_core_popcnt
  megahit_core_no_hw_accel
  megahit_toolkit
  python3
  gzip
  bzip2

Helper examples:
  taf-megahit megahit_core dumpversion
  taf-megahit megahit_core kmax
  taf-megahit megahit_toolkit contig2fastg 119 out/intermediate_contigs/k119.contigs.fa > k119.fastg
  taf-megahit megahit_toolkit readstat < out/final.contigs.fa

Inputs and outputs:
  MEGAHIT accepts plain, gzipped, or bzip2-compressed FASTA/FASTQ reads.
  Typical output is written under -o and includes final.contigs.fa, log,
  options.json, checkpoints.txt, done, and intermediate_contigs/ when kept.

Boundaries:
  This app packages MEGAHIT itself and its official tiny test data. It does
  not download reads, references, taxonomy databases, binning resources, or
  downstream QC/annotation tools. Use other TAFFISH apps such as quast,
  seqkit, kraken2, or downstream annotation tools as needed.

Container:
  image: ghcr.io/taffish/megahit:1.2.9-r1
  platforms: linux/amd64, linux/arm64
  build: source archive v1.2.9 plus fixed Bioconda compatibility patches

Upstream:
  source:  https://github.com/voutcn/megahit
  docs:    https://github.com/voutcn/megahit/wiki
  release: v1.2.9
  license: GPL-3.0-or-later
  citation: Li et al. 2015; Li et al. 2016
