# MEGAHIT

`taf-megahit` packages [MEGAHIT](https://github.com/voutcn/megahit) for TAFFISH.
The tool assembles short reads into contigs without a reference database.

| Package | Value |
| --- | --- |
| Name / kind | `megahit` / `tool` |
| Command / package version | `taf-megahit` / `1.2.10-r2` |
| Upstream | [1.2.10](https://github.com/voutcn/megahit/releases/tag/1.2.10), runtime string `MEGAHIT r20261126` |
| Image | `ghcr.io/taffish/megahit:1.2.10-r2` |
| Platforms | `linux/amd64`, `linux/arm64` |
| Licenses | Apache-2.0 packaging; GPL-3.0-or-later MEGAHIT and driver changes |

## Check your installation

Start in a writable working directory. Pick a **new** output name.

```sh
taf-megahit --help
taf-megahit --version
taf-megahit -- --help
taf-megahit megahit --version
taf-megahit --test -t 1 --keep-tmp-files --tmp-dir /tmp -o check
taf-megahit megahit_toolkit readstat < check/final.contigs.fa
```

The first two commands read wrapper information. The next two reach
MEGAHIT. The package version and the program's date label differ because
the upstream tags `1.2.10` and `r20261126` point to the same commit.
The last command needs a nonempty input stream; an empty stream can print
zero records and meaningless length statistics despite returning success.

The test uses only the small examples shipped by upstream. Without
`--keep-tmp-files`, a successful test removes its own new output directory.
Scratch files inside the container need not survive exit, even with that flag.
Never use a project directory as test output.

## Files and command mode

MEGAHIT accepts FASTA or FASTQ files, optionally compressed with gzip
(`.gz`) or bzip2 (`.bz2`). The examples use different output folders.

```sh
taf-megahit -1 left.fq -2 right.fq -o paired -t 2
taf-megahit --12 interleaved.fq -o interleaved -t 2
taf-megahit -r reads.fa -o single -t 2
```

- Paired files must have matching counts and record order. Do not rely on
  the program to verify mate names or reject a truncated second file.
  Interleaved files alternate mates and require an even record count.
- Use simple paths, including the full working path. Avoid whitespace,
  commas and shell punctuation in input and scratch paths. Upstream uses
  whitespace-separated file lists and pipes for compressed data. The final
  merge accepts spaces, but that does not change the earlier input reader.
  For a spaced output name, supply a separate, simple writable parent with
  `--tmp-dir` and check that the wrapper passes the name as one argument.
- Compressed inputs and the bundled test need named pipes (FIFOs). Some
  shared mounts, including the tested macOS Podman share, allow ordinary
  writes but refuse `mkfifo`. Use plain inputs or set `--tmp-dir` to a
  writable Linux filesystem with FIFO support and sufficient space. For a
  small check, `--tmp-dir /tmp` works, but container scratch can disappear
  on exit. For recovery, choose persistent scratch accessible at the same
  path. Change to a fresh output name after a failed attempt.
- `-t` selects workers. An omitted count or zero uses the processors
  detected inside the container. Check the allocation first. The memory
  option is a fraction only strictly between zero and one; **1 means one
  byte**, not 100%. Detected host memory can exceed a container limit.
- Options go to the default driver. A leading program name selects command
  mode. Use `taf-megahit megahit --help` for native help. A leading `--`
  also forwards option-like words at runtime; a `--compile` preview can
  retain the separator. Do not execute a preview as a substitute for the wrapper.

The [bundled interface](docs/interface.cwl) describes common layouts,
in-place recovery, retained and disposable tests, selected toolkit
operations, help, preview and version queries.
It covers only part of the CLI. Use native help for mixed libraries, repeated
inputs and advanced options. The form does not collect arbitrary output
directories for you.

## Output and recovery

| Location inside the output folder | What to check |
| --- | --- |
| `final.contigs.fa` | Default final result. It can be empty if no records qualify. An explicit prefix changes the filename to `PREFIX.contigs.fa`. |
| `log` or `PREFIX.log` | Progress, diagnostics and the final summary. Compare this with the actual file. |
| `options.json`, `checkpoints.txt`, `done` | Saved settings, stage markers and the completion marker. None is a checksum of the final result. |
| `intermediate_contigs/` | Round-specific files. For FASTG, choose an actual nonempty `kN.contigs.fa` and use its own N, not the last configured value. |

For example, if the test produced a nonempty round 59 file, this writes
FASTG to standard output:

```sh
taf-megahit megahit_toolkit contig2fastg 59 check/intermediate_contigs/k59.contigs.fa
```

### Resume an interrupted job

Use this only for your own **interrupted, non-test job**. Make sure the
old process has stopped. Back up the original directory and scratch files
before proceeding. Never resume an untrusted, completed or copied job.

1. Check `options.json`, `checkpoints.txt` and the log. Confirm that the
   saved paths still point to your original inputs, output, intermediates
   and persistent scratch space. Use the same build, working directory
   and mounts. A staged copy cannot redirect the saved paths.
2. Run `taf-megahit --continue -o interrupted` once, replacing
   `interrupted` with that existing directory. The explicit equivalent is
   `taf-megahit megahit --continue -o interrupted`. Choose one form.
   Supply only the directory. The driver reloads the saved options.
3. Look for `Continue mode activated` on standard error. Check which stages
   the log says were skipped, then inspect the actual result file and
   completion markers. A skipped stage can leave a missing file even
   after exit 0. An empty file and a missing file mean different things.

Recovery updates the existing run in place. It can append to the log and
checkpoints, overwrite settings and results, and remove the saved scratch
directory unless the original job kept temporary files. Writes and cleanup
can reach outside the directory named by `-o`.

If `options.json` is missing, the driver switches to normal mode. It
refuses an existing directory, but a misspelled path can create a new
directory, an empty result and a `done` file with exit code 0. No recovery
took place. Without usable checkpoints the driver can repeat work. If state is incomplete, preserve the evidence and start a new job
in a fresh directory. Avoid `--force` because old intermediates may remain.

## Packaging changes

Revision 2 adds both resume forms and a disposable test to the English
help-v1 interface. The executable, I/O patch and build recipe are
unchanged from revision 1.

The [public driver patch](docker/megahit-1.2.10-io.patch) applies to
`src/megahit` after CMake copies it into the installation. It does not
change the native cores, algorithms or thresholds.

1. Pass the sorted intermediate file list and the last round file literally,
   without splitting a shell command at spaces.
2. Check both merge processes and the output writer. A failed merge must
   not advance the checkpoint or report successful completion. An empty
   file is not by itself an I/O error.
3. Require a new test directory even with `--force`. Reject test resumes,
   including saved test settings, and check the directory identity before
   normal test cleanup.

## Contents and resources

The image includes the Python driver, the three MEGAHIT core programs,
`megahit_toolkit` (linked to the portable core), the upstream toy files,
Bash, gzip, bzip2, coreutils, Python 3, zlib, OpenMP and C++ runtime libraries.
It provides no GUI, background service, automatic downloads, database
manager, model cache or separate downstream analysis tools. Inputs are
project files. The wrapper uses the caller's UID and GID with Docker and
Podman (including keep-id for rootless Podman); Apptainer uses the caller
directly. You do not need to add user flags or shared resource mounts.

[Dockerfile](docker/Dockerfile) builds the [official source archive](https://codeload.github.com/voutcn/megahit/tar.gz/refs/tags/1.2.10)
at commit `0efc70c0af8d6bdd3b47cd320cb5dba5b251302d`, archive SHA-256
`9b197166bea1df7b75c755b4864009e7e0b6f7cda958a43ba53f26307c414b00`.
The former compatibility patches are not used. The Debian base is pinned by
digest; distribution packages are not a frozen snapshot. The image keeps
the matching source archive, patch, README, changelog and upstream license in
`/opt/megahit/share/doc/megahit/`.

## Validation

Build-time checks cover installation, program startup and script syntax.
The offline smoke tests check command availability, versions, help, shared
libraries, the packaged test in a path containing a space and FASTG output.
Release checks also cover actual wrapper binds, non-root permissions,
failure propagation and existing-directory protection. These are packaging
checks, not scientific validation or a performance benchmark.

| Native platform | Packaging checks on 2026-12-17 |
| --- | --- |
| Linux amd64 (xjp) | Docker and Podman normal and read-only roots, Apptainer read-only SIF, all three real wrappers |
| Linux arm64 | Docker and Podman normal and read-only roots, both real wrappers |

TAFFISH 0.13.0 checked the interface and generated the wrapper. The arm64
host used Core 0.13.0. The Linux amd64 runner executed the generated wrapper
with Core 0.12.0; that is a runtime compatibility check, not a help-v1
validation by the older Core. The small checks used writable container
scratch for compressed input on macOS Podman, as described above.

## References

See the [upstream manual](https://github.com/voutcn/megahit/wiki) and the
MEGAHIT papers by Li et al. [2015](https://doi.org/10.1093/bioinformatics/btv033)
and [2016](https://doi.org/10.1016/j.ymeth.2016.02.020).
