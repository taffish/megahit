taf-megahit 1.2.10-r2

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
  taf-megahit megahit --continue -o interrupted

Inputs and options:
  Supply FASTA or FASTQ files, plain or ending in .gz or .bz2.
  -1 and -2 take matching, ordered mates. --12 takes alternating pairs.
  -r takes unpaired reads. Use simple filenames in the current directory.
  -o DIR        Choose a new directory for a new job (default megahit_out).
  --continue    Use -o with the original directory of an interrupted job.
  -t N          Set a positive worker count within your CPU allocation.
  --tmp-dir DIR Use an existing writable scratch parent without spaces.
  --test        Use bundled data. Add --keep-tmp-files to retain results.

Results and cautions:
  Check DIR/final.contigs.fa and DIR/log. A valid result can be empty.
  Avoid --force. Self-tests refuse existing paths and cannot be resumed.
  The two resume commands above are alternatives. Run only one of them.
  Back up your own stopped, non-test job first. Check options.json,
  checkpoints.txt, original inputs, intermediate files and scratch paths.
  Keep the same build, working directory and mounts. Saved settings control
  writes and may cause deletion of the original scratch directory.
  If options.json is missing, the driver switches to normal mode.
  A mistyped directory can yield empty output and exit 0. A skipped
  stage can leave a file missing. Verify the log and result yourself.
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
