## About this volume
This volume covers shell scripting and Linux for a backend engineer: what an interviewer asks ("what does `set -euo pipefail` do?", "find the ten most frequent IPs in this log"), and the scripts you would actually write at work.

Written so far: SH1 (Bash fundamentals). Text processing, files and processes, thirty practical scripts, safe and portable scripting, the Linux troubleshooting playbook and the optional topics follow in the next batch and use the same format.

## macOS and Linux are different
Interview answers assume Linux with GNU tools and a recent bash. The machine these scripts were tested on is a Mac, so two things matter:
- macOS ships bash **3.2**. Associative arrays, `mapfile` and a few other features need bash 4 or later. Blocks that need them are marked `bash linux` in the source and are only syntax-checked by the build; the text says so.
- macOS uses **BSD** versions of `sed`, `awk`, `date`, `xargs` and others. Where a command behaves differently from the GNU version, the answer says which is which. Do not assume that a one-liner copied from here behaves the same on both.

## How the scripts were tested
Every script marked *tested* was run with `/bin/bash` (3.2) in a temporary directory with a minimal `PATH`, and checked itself with assertions. A script never touches anything outside its temporary directory. Scripts that need Linux were not run; they were only checked with `bash -n`.

## Versions
bash 3.2.57 (macOS system bash), BSD `awk` 20200816, `jq` from the system. GNU coreutils, GNU `sed` and ShellCheck were not available on the build machine; run ShellCheck yourself on any script you adapt.
