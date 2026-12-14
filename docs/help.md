taf-megahit 1.2.10-r1

Purpose:
  Assemble short reads into contigs, or check the installation with toy data.

Usage:
  taf-megahit -1 left.fq -2 right.fq -o paired -t 2
  taf-megahit --12 interleaved.fq -o interleaved -t 2
  taf-megahit -r reads.fa -o single -t 2

Common tasks:
  taf-megahit --test -t 1 --keep-tmp-files --tmp-dir /tmp -o check
  taf-megahit megahit_toolkit readstat < check/final.contigs.fa
  taf-megahit --continue -o interrupted

Inputs and options:
  Supply FASTA or FASTQ files, plain or ending in .gz or .bz2.
  -1 and -2 take matching, ordered mates. --12 takes alternating pairs.
  -r takes unpaired reads. Use simple filenames in the current directory.
  -o DIR        Choose a new output directory (default: megahit_out).
  -t N          Set a positive worker count within your CPU allocation.
  --tmp-dir DIR Use an existing writable scratch parent without spaces.
  --test        Use bundled data. Add --keep-tmp-files to retain results.

Results and cautions:
  Check DIR/final.contigs.fa and DIR/log. A valid result can be empty.
  Use a fresh directory, not --force. Self-tests refuse existing paths.
  Resume only an interrupted non-test run with its files and paths intact.
  Keep input and scratch paths free of spaces, commas and shell characters.
  Compressed input needs named pipes. If a shared mount blocks them, use
  --tmp-dir /tmp for small jobs only. Container scratch is not persistent.

More help:
  taf-megahit megahit --help
  taf-megahit megahit --version
  https://github.com/taffish/megahit#readme

Wrapper options:
  -h, --help       Show this help.
  -v, --version    Show the wrapper version.
  --compile        Print the generated shell without running it.
  --               Pass leading options to MEGAHIT, e.g. taf-megahit -- -h.
