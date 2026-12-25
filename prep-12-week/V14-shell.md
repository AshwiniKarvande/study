# V14 · Shell scripting and Linux

**Bash, text processing, processes, practical scripts and troubleshooting**

Interview preparation programme · V14 · prepared 23 December 2026 · 1 topic · 15 questions

## How to use this volume

Every topic has four parts. **Notes** give the mental model and the facts a question assumes, and end in a cheat sheet. **Questions** each have a short answer to say aloud and a detailed answer with the reasoning. **Practice** has hands-on exercises. **Further reading** lists external sources.

Every topic and every question carries a rating that tells you how deep to prepare:

| Rating | Label | How deep to prepare |
|---|---|---|
| ★★★ | Must have | Asked in most senior interviews, or the base for everything else. Prepare in depth: understand the detailed answer, be able to code or draw it, and say the short answer aloud without notes. |
| ★★ | Should have | Asked often, or a likely follow-up. Know the short answer cold and the main trade-offs; skim the detailed answer. |
| ★ | Good to have | A differentiator or an occasional deep dive. Read once and remember the short answer; go deeper only if the job posting or your résumé points there. |

**Study paths.** Must have only: read the ★★★ questions (listed below). Standard: ★★★ and ★★. Everything: all questions in order. When time is short, drop the ★ items first.

**Short and detailed answers.** The short answer is the version to say first. It stands alone and is what you revise from. In the Word file it is a serif font in an amber box; in the Markdown file it is the only block quote labelled SHORT ANSWER. The detailed answer follows with the reasoning, trade-offs and examples. Callouts mark a worked **Example**, a **Watch out** (a trap or common mistake) and **Sample wording** (words to say aloud).

**Code.** Blocks marked *tested* were compiled and run before this document was built, so they work as printed. Fragments are not marked.

**Links.** External links were opened when the document was written. A site that blocks automated checks is marked in the build report; if one fails later, search for the page title.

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

<a id="contents"></a>

## Contents

| Topic | Title | Rating | Questions |
|---|---|---|---|
| [SH1](#sh1) | Bash fundamentals | ★★ Should have | 15 |

**Still to come in this volume:** SH2 Text-processing toolkit, SH3 Files, redirects, processes, signals and cron, SH4 Thirty practical scripts, SH5 Safe and portable scripting, SH6 Linux troubleshooting playbook, SH7 Bash vs Python, SH8 Shell in CI and containers.

## Questions by rating

#### ★★★ Must have: 4 questions

- [SH1.2](#sh1-2) Why do you quote variables, and what happens if you do not?
- [SH1.6](#sh1-6) How do exit codes work, and what is the difference between return and exit?
- [SH1.7](#sh1-7) What does set -euo pipefail do, and where does it fail?
- [SH1.12](#sh1-12) How do you clean up with trap?

#### ★★ Should have: 10 questions

- [SH1.1](#sh1-1) Why start a script with #!/usr/bin/env bash, and how does bash run a script?
- [SH1.3](#sh1-3) How does parameter expansion work (defaults, trimming, replacement, length)?
- [SH1.4](#sh1-4) What is the difference between [ ], [[ ]] and (( )), and which tests exist?
- [SH1.5](#sh1-5) What are the pitfalls of while read loops?
- [SH1.8](#sh1-8) What is the difference between \$@ and \$\*?
- [SH1.9](#sh1-9) How do arrays and associative arrays work, and why does macOS lack some of them?
- [SH1.10](#sh1-10) What are here-documents, here-strings, command substitution and process substitution?
- [SH1.11](#sh1-11) What is the difference between a subshell, source and exec?
- [SH1.13](#sh1-13) How do you parse options with getopts and shift?
- [SH1.15](#sh1-15) How do bash 3.2 on macOS and bash 5 on Linux, and BSD and GNU tools, differ?

#### ★ Good to have: 1 question

- [SH1.14](#sh1-14) How do you debug a script, and why use printf instead of echo?

---

<a id="sh1"></a>

## SH1 · Bash fundamentals

[↑ Contents](#contents)

**★★ Should have.** **How deep to prepare.** Shell questions come up in senior backend interviews as log-parsing tasks and as "what does this line do?". Know quoting, exit codes, set -euo pipefail and trap well (those are the three-star questions); the rest at the level of one clear paragraph.

<a id="sh1-notes"></a>

### Notes

Bash reads a line, splits it into words, expands what it finds (variables, globs, command substitution), and only then runs the command. Almost every shell bug comes from forgetting that unquoted expansions are split into words and globbed again. The second source of bugs is exit codes: every command returns a number, zero means success, and bash only stops on failure if you ask it to.

#### How bash processes a command line

1. Read the line and split it into tokens, respecting quotes.
2. Expand: braces, tilde, parameters and variables, command substitution, arithmetic.
3. Word splitting on `$IFS` (space, tab, newline) for unquoted results.
4. Pathname expansion (globbing: `*`, `?`, `[...]`) for unquoted words.
5. Run the command and collect its exit status in `$?`.

#### Quoting cheat table

| Form | Result | Use |
|---|---|---|
| `"$x"` | one word, no globbing | almost always |
| `$x` | split on whitespace, then globbed | almost never |
| `'text $x'` | literal text | regular expressions, `awk` programs |
| `"$(cmd)"` | output of `cmd` as one word | capturing output |
| `"$@"` | each argument as its own word | passing arguments on |
| `"$*"` | all arguments as one word | joining with the first `IFS` character |

#### Exit status cheat table

| Value | Meaning |
|---|---|
| 0 | success |
| 1 to 125 | the command's own failure codes (`grep` uses 1 for "no match", 2 for an error) |
| 126, 127 | found but not executable; command not found |
| 128 + n | killed by signal n (130 is Ctrl-C, 137 is `kill -9`) |

#### macOS and Linux

macOS ships bash 3.2 (from 2007) and BSD tools; Linux servers have bash 5 and GNU tools. Associative arrays, `mapfile` and `${var,,}` need bash 4 or later. This volume marks such examples `bash linux`: they are only syntax-checked here.

**Watch out.** A script that "works on my Mac" may fail on Linux (GNU `sed -i` takes no suffix, BSD `sed -i` needs one) and the other way round. Say which one you target.

**Cheat sheet**

- Quote every expansion: `"$var"`, `"$(cmd)"`, `"$@"`.
- Use `#!/usr/bin/env bash` and say in a comment which bash version you need.
- `[[ ]]` is bash only and safer (no word splitting, pattern and regex matching); `[ ]` is POSIX.
- `$?` is the last exit status; `||` and `&&` chain on it; `!` negates it.
- `set -euo pipefail`: stop on error, error on unset variables, fail a pipeline if any part fails. Not a guarantee.
- `set -e` is ignored inside `if` conditions, after `||` and `&&`, and in command substitutions assigned with `local x=$(...)`.
- `while read` in a pipeline runs in a subshell: its variable changes are lost.
- Use `read -r` and `IFS=` to read lines literally.
- `trap 'cleanup' EXIT` runs on every exit; use `mktemp -d` for temporary files.
- `"$@"` keeps arguments intact; `$*` and unquoted `$@` re-split them.
- A subshell `( ... )` cannot change the parent's variables or directory; `source file` can.
- `printf '%s\n' "$x"` is safer than `echo` (which treats `-n` and escapes differently between shells).
- `command -v tool` tests whether a tool exists.
- `set -x` prints each command before it runs; set `PS4` to see file and line.

<a id="sh1-questions"></a>

### Questions

- [SH1.1](#sh1-1) ★★ Why start a script with #!/usr/bin/env bash, and how does bash run a script?
- [SH1.2](#sh1-2) ★★★ Why do you quote variables, and what happens if you do not?
- [SH1.3](#sh1-3) ★★ How does parameter expansion work (defaults, trimming, replacement, length)?
- [SH1.4](#sh1-4) ★★ What is the difference between [ ], [[ ]] and (( )), and which tests exist?
- [SH1.5](#sh1-5) ★★ What are the pitfalls of while read loops?
- [SH1.6](#sh1-6) ★★★ How do exit codes work, and what is the difference between return and exit?
- [SH1.7](#sh1-7) ★★★ What does set -euo pipefail do, and where does it fail?
- [SH1.8](#sh1-8) ★★ What is the difference between \$@ and \$\*?
- [SH1.9](#sh1-9) ★★ How do arrays and associative arrays work, and why does macOS lack some of them?
- [SH1.10](#sh1-10) ★★ What are here-documents, here-strings, command substitution and process substitution?
- [SH1.11](#sh1-11) ★★ What is the difference between a subshell, source and exec?
- [SH1.12](#sh1-12) ★★★ How do you clean up with trap?
- [SH1.13](#sh1-13) ★★ How do you parse options with getopts and shift?
- [SH1.14](#sh1-14) ★ How do you debug a script, and why use printf instead of echo?
- [SH1.15](#sh1-15) ★★ How do bash 3.2 on macOS and bash 5 on Linux, and BSD and GNU tools, differ?

---

<a id="sh1-1"></a>

#### SH1.1 · ★★ · Why start a script with `#!/usr/bin/env bash`, and how does bash run a script?

> **SHORT ANSWER**
>
> **The first line (the shebang) tells the kernel which interpreter runs the file.** `#!/usr/bin/env bash` finds `bash` on the `PATH`, so it works where bash is not in `/bin` (macOS with a newer bash from Homebrew, NixOS, containers). `#!/bin/bash` pins the system bash.
>
> The file must be executable (`chmod +x`); `bash script.sh` ignores the shebang.

**DETAILED ANSWER**

When you run `./script.sh` the kernel reads the shebang, starts the interpreter and passes the script path. A script run this way is a child process: it cannot change your shell's variables or directory (use `source` for that). The shebang is not needed for `sh script.sh` or `bash script.sh`. `#!/bin/sh` promises only POSIX features: on Debian `sh` is `dash`, which has no `[[ ]]`, arrays or `local -n`.

**Follow-ups to expect**

- `env bash` versus `/bin/bash`? `env` follows the user's `PATH` (flexible, slightly less predictable); `/bin/bash` is fixed. Pick one on purpose.
- Why `chmod +x`? Without the execute bit the kernel refuses to run it directly ("Permission denied").

**See also:** [SH1.11](#sh1-11)

**Read more:** [GNU Bash manual: Shell scripts](https://www.gnu.org/software/bash/manual/bash.html#Shell-Scripts)

---

<a id="sh1-2"></a>

#### SH1.2 · ★★★ · Why do you quote variables, and what happens if you do not?

> **SHORT ANSWER**
>
> **Unquoted expansions are split into words on whitespace and then expanded as globs.** A file name with a space becomes two arguments, and a value such as `*` expands to every file in the directory. `"$var"` keeps it as exactly one word.
>
> **Quote every `$var`, `$(cmd)` and `$@`.** Leave quotes off only when you want splitting, and then say so in a comment.

**DETAILED ANSWER**

`rm $file` with `file="my report.txt"` runs `rm my report.txt`, which tries to delete two files. With `file="*"` it deletes everything in the directory. Single quotes stop all expansion, which you want for regular expressions and `awk` programs. Inside `[[ ]]` the left side needs no quotes, but quote the right side of `==` if you want a literal match instead of a pattern.

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

x="a b"
set -- $x                       # unquoted: split into two words
check "$#" "2"
set -- "$x"                     # quoted: one word
check "$#" "1"

dir=$(mktemp -d)
cd "$dir" || exit 1
touch "my file.txt" other.txt
count_unquoted() { echo $#; }
f="my file.txt"
check "$(count_unquoted $f)" "2"      # two arguments: a classic bug
check "$(count_unquoted "$f")" "1"
star="*"
check "$(count_unquoted $star)" "2"   # the glob expanded to the two files
check "$(count_unquoted "$star")" "1"
cd / && rm -rf "$dir"
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- When do you not quote? Inside `(( ))`, in assignments (`a=$b` is safe), and in `[[ ]]` on the left side.
- What is `IFS`? The set of characters used for word splitting. Setting `IFS=` (empty) in `read` keeps leading spaces.

**Watch out.** ShellCheck reports unquoted expansions as SC2086. Treat it as an error.

**See also:** [SH1.3](#sh1-3) · [SH1.8](#sh1-8)

**Read more:** [Greg's wiki: Quotes](https://mywiki.wooledge.org/Quotes) · [ShellCheck SC2086](https://www.shellcheck.net/wiki/SC2086)

---

<a id="sh1-3"></a>

#### SH1.3 · ★★ · How does parameter expansion work (defaults, trimming, replacement, length)?

> **SHORT ANSWER**
>
> **`${var:-default}` uses a default when `var` is unset or empty; `${var:?message}` aborts if it is missing.** `${var%suffix}` and `${var#prefix}` remove the shortest match from the end or the start (`%%` and `##` the longest). `${var/old/new}` replaces the first match, `${var//old/new}` all; `${#var}` is the length; `${var:2:3}` is a substring.
>
> They run inside the shell, with no extra process, so they beat `basename`, `sed` and `cut` in loops.

**DETAILED ANSWER**

Common idioms: `${file%.txt}` strips the extension; `${path##*/}` is the base name; `${path%/*}` is the directory; `${1:?usage: script FILE}` makes a required argument. `${var:=default}` also assigns the default.

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

unset name
check "${name:-guest}" "guest"
path="/var/log/app/server.log.gz"
check "${path##*/}" "server.log.gz"          # base name
check "${path%/*}" "/var/log/app"            # directory
check "${path%.gz}" "/var/log/app/server.log"
check "${path%%.*}" "/var/log/app/server"    # longest match from the end
s="a-b-c"
check "${s/-/_}" "a_b-c"
check "${s//-/_}" "a_b_c"
check "${#s}" "5"
check "${s:2:3}" "b-c"
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- `:-` or `-`? `${v:-x}` also replaces an empty value; `${v-x}` only an unset one.
- Case conversion `${v^^}`? Bash 4 and later only (not on macOS bash 3.2).

**See also:** [SH1.2](#sh1-2)

**Read more:** [GNU Bash manual: Shell Parameter Expansion](https://www.gnu.org/software/bash/manual/bash.html#Shell-Parameter-Expansion)

---

<a id="sh1-4"></a>

#### SH1.4 · ★★ · What is the difference between `[ ]`, `[[ ]]` and `(( ))`, and which tests exist?

> **SHORT ANSWER**
>
> **`[ ]` is the POSIX `test` command: it needs quotes and uses `-eq`, `-lt` for numbers.** **`[[ ]]` is a bash keyword: no word splitting on variables, supports `&&`, `||`, pattern matching (`==` with `*`) and regex (`=~`).** **`(( ))` is arithmetic: `(( count > 3 ))` and `i++` with normal operators.**
>
> In bash scripts prefer `[[ ]]` for strings and files and `(( ))` for numbers; in `sh` scripts you must use `[ ]`.

**DETAILED ANSWER**

Frequent tests: `-f file` (regular file), `-d dir`, `-e` (exists), `-s` (not empty), `-r -w -x` (permissions), `-z str` (empty), `-n str` (not empty). String `==` compares text (a pattern inside `[[ ]]` unless the right side is quoted), `-eq` compares numbers (`[ 10 -gt 9 ]`, while the string comparison `[[ 10 > 9 ]]` is false because `>` compares text).

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

n=10
[[ $n -gt 9 ]] || exit 1
(( n > 9 )) || exit 1
[[ "10" > "9" ]] && exit 1              # string comparison: "1" sorts before "9", so this is false
f="report.final.txt"
[[ $f == *.txt ]] || exit 1             # pattern match
[[ $f =~ ^report\.([a-z]+)\. ]] || exit 1
check "${BASH_REMATCH[1]}" "final"
empty=""
[[ -z $empty ]] || exit 1
d=$(mktemp -d)
[[ -d $d && ! -f $d ]] || exit 1
rmdir "$d"
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- Why does `[ $x = y ]` break when `x` is empty? It becomes `[ = y ]`, a syntax error. Quote it, or use `[[ ]]`.
- `-a` and `-o` inside `[ ]`? Avoid them; use `&&` and `||` between two tests.

**Watch out.** `(( ))` returns status 1 when the expression is 0, which kills a script under `set -e` (for example `(( count++ ))` when `count` is 0).

**See also:** [SH1.7](#sh1-7)

**Read more:** [GNU Bash manual: Conditional Constructs](https://www.gnu.org/software/bash/manual/bash.html#Conditional-Constructs)

---

<a id="sh1-5"></a>

#### SH1.5 · ★★ · What are the pitfalls of `while read` loops?

> **SHORT ANSWER**
>
> **A loop at the end of a pipeline runs in a subshell, so variables it changes are lost afterwards.** Feed it from a here-string, a file (`done < file`) or process substitution (`done < <(cmd)`) instead.
>
> **Always write `while IFS= read -r line`:** `-r` stops backslash processing, and `IFS=` keeps leading and trailing spaces. A last line without a newline is skipped unless you also test `|| [ -n "$line" ]`.

**DETAILED ANSWER**

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

n=0
printf 'a\nb\nc\n' | while read -r line; do n=$((n + 1)); done
check "$n" "0"                                   # the loop ran in a subshell: n is unchanged

n=0
while read -r line; do n=$((n + 1)); done <<< "$(printf 'a\nb\nc')"
check "$n" "3"                                   # here-string: same shell, variable kept

n=0
while read -r line; do n=$((n + 1)); done < <(printf 'a\nb\nc\n')
check "$n" "3"                                   # process substitution

last=""
while IFS= read -r line || [ -n "$line" ]; do last="$line"; done <<< "no newline at the end"
check "$last" "no newline at the end"
check "$(printf '  keep  \n' | { IFS= read -r l; printf '%s' "$l"; })" "  keep  "
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- Why is `for line in $(cat file)` wrong? It splits on every whitespace and globs. Use `while read`.
- Reading from a command that also reads stdin (`ssh`, `ffmpeg`) inside the loop eats the input: give it `< /dev/null`.

**Watch out.** Bash 4.2 and later can run the last element of a pipeline in the current shell with `shopt -s lastpipe` (when job control is off); do not depend on it.

**See also:** [SH1.9](#sh1-9)

**Read more:** [Greg's wiki: BashFAQ 001, how to read a file line by line](https://mywiki.wooledge.org/BashFAQ/001)

---

<a id="sh1-6"></a>

#### SH1.6 · ★★★ · How do exit codes work, and what is the difference between `return` and `exit`?

> **SHORT ANSWER**
>
> **Every command returns an exit status 0 to 255; zero means success.** `$?` holds the last one. `if`, `&&` and `||` test it. `return n` leaves a function, `exit n` leaves the whole shell (or subshell).
>
> **In a pipeline the status is the last command's, unless `set -o pipefail` is on;** `${PIPESTATUS[@]}` holds all of them.

**DETAILED ANSWER**

Conventions: 0 success, 1 general error, 2 misuse, 126 not executable, 127 not found, 128 + n killed by signal n. `grep` returns 1 for "no match", which is not an error: handle it explicitly. A function's status is its last command's, unless you `return`. Capture the status right away, because the next command overwrites `$?`.

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

ok() { return 0; }
fail() { return 3; }
ok; check "$?" "0"
fail; check "$?" "3"
fail || check "$?" "3"                          # || runs when the left side failed
echo hi | grep -q nomatch; check "$?" "1"       # grep: 1 means no match, not an error
true | false | true; check "$?" "0"             # the last command decides
false | true; check "${PIPESTATUS[0]}" "1"      # but PIPESTATUS keeps all of them
( exit 7 ); check "$?" "7"                      # exit leaves the subshell only
"$BASH" -c 'exit 9'; check "$?" "9"
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- What does `command || true` do? It forces success, to ignore an expected failure.
- Your script's own exit code? The last command's status, or whatever you pass to `exit`. Make it meaningful for callers and CI.

**See also:** [SH1.7](#sh1-7) · [SH1.12](#sh1-12)

**Read more:** [GNU Bash manual: Exit Status](https://www.gnu.org/software/bash/manual/bash.html#Exit-Status)

---

<a id="sh1-7"></a>

#### SH1.7 · ★★★ · What does `set -euo pipefail` do, and where does it fail?

> **SHORT ANSWER**
>
> **`-e` exits when a command fails, `-u` treats an unset variable as an error, and `-o pipefail` makes a pipeline fail if any command in it fails.** It catches many mistakes, but it is not a safety net.
>
> **Gaps:** `-e` is ignored in `if` conditions, in the left side of `&&` and `||`, and in `local x=$(failing)` (the status of `local` hides it). Failures in subshells and command substitutions may be lost, and `(( i++ ))` from 0 returns 1.

**DETAILED ANSWER**

Why teams use it: without it a script keeps running after a failed `cd`, and then does `rm -rf *` in the wrong directory. Why it is not enough: you still have to handle failures you expect (`grep -q`, `diff`), and write explicit checks (`cd dir || exit 1`). Use `trap 'echo "failed at line $LINENO" >&2' ERR` to see where it stopped. Declare and assign separately: `local x; x=$(cmd)`.

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

"$BASH" -c 'set -e; false; echo not-reached' >/dev/null; check "$?" "1"      # -e stops at the failure
"$BASH" -c 'set -u; echo "$undefined_var"' 2>/dev/null; [ "$?" -ne 0 ] || exit 1   # -u: unset variable is an error
"$BASH" -c 'false | true' ; check "$?" "0"                                    # without pipefail the pipeline succeeds
"$BASH" -c 'set -o pipefail; false | true'; check "$?" "1"                    # with pipefail it fails
"$BASH" -c 'set -e; if false; then :; fi; echo reached' >/dev/null; check "$?" "0"   # -e is off in conditions
"$BASH" -c 'set -e; f() { local x=$(false); echo reached; }; f' >/dev/null; check "$?" "0"   # local hides the failure
"$BASH" -c 'set -e; f() { local x; x=$(false); echo reached; }; f' >/dev/null; check "$?" "1"  # split: it is caught
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- Should every script use it? For scripts that must not continue after an error, yes, together with explicit handling. Interactive shells should not.
- Alternative? Explicit `|| exit 1` or a `die` function after each critical command.

**Watch out.** Copying `set -euo pipefail` into a script does not make it correct. Test the failure paths.

**See also:** [SH1.6](#sh1-6) · [SH1.12](#sh1-12)

**Read more:** [BashFAQ 105: why doesn't set -e do what I expected?](https://mywiki.wooledge.org/BashFAQ/105) · [GNU Bash manual: The Set Builtin](https://www.gnu.org/software/bash/manual/bash.html#The-Set-Builtin)

---

<a id="sh1-8"></a>

#### SH1.8 · ★★ · What is the difference between `$@` and `$*`?

> **SHORT ANSWER**
>
> **`"$@"` expands to each argument as a separate word, exactly as given; `"$*"` joins them into one word with the first character of `IFS`.** Unquoted, both are split again on whitespace and globbed, so both break arguments that contain spaces.
>
> **Pass arguments on with `"$@"`.** Use `"$*"` only to build one string, for example for a log message.

**DETAILED ANSWER**

`$#` is the number of arguments, `shift` removes the first one, `$1` to `$9` and `${10}` are the individual ones. `"${@:2}"` means "all but the first".

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

count() { echo $#; }
forward_at() { count "$@"; }
forward_star() { count "$*"; }
forward_unquoted() { count $@; }
check "$(forward_at "a b" c)" "2"            # arguments kept intact
check "$(forward_star "a b" c)" "1"          # joined into one word
check "$(forward_unquoted "a b" c)" "3"      # re-split: "a", "b", "c"
joined() { local IFS=,; echo "$*"; }
check "$(joined x y z)" "x,y,z"              # "$*" with IFS gives a delimited string
rest() { shift; echo "$#"; }
check "$(rest 1 2 3)" "2"
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- How do you loop over arguments? `for arg in "$@"`, or simply `for arg` (it defaults to `"$@"`).
- Arguments with leading dashes? `--` marks the end of options.

**See also:** [SH1.2](#sh1-2) · [SH1.13](#sh1-13)

**Read more:** [GNU Bash manual: Special Parameters](https://www.gnu.org/software/bash/manual/bash.html#Special-Parameters)

---

<a id="sh1-9"></a>

#### SH1.9 · ★★ · How do arrays and associative arrays work, and why does macOS lack some of them?

> **SHORT ANSWER**
>
> **Indexed arrays work in every bash: `arr=(a b c)`, `"${arr[@]}"` for all elements, `${#arr[@]}` for the count, `arr+=(d)` to append.** **Associative arrays (`declare -A`) and `mapfile`/`readarray` need bash 4 or later,** so they fail on macOS's bash 3.2.
>
> Quote `"${arr[@]}"`, or elements with spaces will split.

**DETAILED ANSWER**

Use arrays to hold lists of arguments or file names safely instead of space-separated strings. For lookups on bash 3.2 use `case`, or two parallel arrays, or switch to a tool like `awk`. Bash arrays have no nesting.

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

files=("my file.txt" "b.txt")
files+=("c.txt")
check "${#files[@]}" "3"
count() { echo $#; }
check "$(count "${files[@]}")" "3"            # quoted: names with spaces stay intact
check "$(count ${files[@]})" "4"              # unquoted: "my file.txt" splits
check "${files[1]}" "b.txt"
check "${files[@]:1:1}" "b.txt"               # slice
echo ok
```
*tested: compiled and run*

```bash
# needs bash 4 or later (not the macOS system bash 3.2)
declare -A age=([ann]=31 [bob]=17)
age[cy]=44
for name in "${!age[@]}"; do echo "$name ${age[$name]}"; done
mapfile -t lines < <(printf 'a\nb\n')
echo "${#lines[@]}"
```

**Follow-ups to expect**

- How do you check for the bash version in a script? `(( BASH_VERSINFO[0] >= 4 )) || { echo "bash 4+ needed" >&2; exit 1; }`.
- Why not store lists in a string? Names with spaces cannot be recovered reliably.

**See also:** [SH1.2](#sh1-2) · [SH1.15](#sh1-15)

**Read more:** [GNU Bash manual: Arrays](https://www.gnu.org/software/bash/manual/bash.html#Arrays)

---

<a id="sh1-10"></a>

#### SH1.10 · ★★ · What are here-documents, here-strings, command substitution and process substitution?

> **SHORT ANSWER**
>
> **A here-document (`<<EOF`) feeds a block of text to a command's stdin; a here-string (`<<<"text"`) feeds one string.** **Command substitution `$(cmd)` replaces itself with the command's output** (trailing newlines removed). **Process substitution `<(cmd)` gives a file name that reads the command's output,** so a command that needs a file can read a stream.
>
> Quote the delimiter (`<<'EOF'`) to stop variable expansion inside the text.

**DETAILED ANSWER**

Use `<<-EOF` to strip leading tabs. Prefer `$(...)` to backticks: it nests and is clearer. Process substitution is how you diff two command outputs (`diff <(sort a) <(sort b)`) or loop without a pipeline subshell. It is a bash feature, not POSIX.

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

name="world"
text=$(cat <<EOF
hello $name
EOF
)
check "$text" "hello world"
literal=$(cat <<'EOF'
hello $name
EOF
)
check "$literal" 'hello $name'                 # quoted delimiter: no expansion
check "$(tr a-z A-Z <<< "abc")" "ABC"          # here-string
check "$(diff <(printf 'a\nb\n') <(printf 'a\nb\n') && echo same)" "same"
check "$(printf 'x\n\n')" "x"                  # command substitution strips trailing newlines
check "$(printf 'x\ny\n')" "x
y"                                             # newlines inside the output are kept
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- `$(( ))` versus `$( )`? The first is arithmetic, the second runs a command.
- Why not backticks? They do not nest cleanly and are hard to read.

**See also:** [SH1.5](#sh1-5)

**Read more:** [GNU Bash manual: Redirections](https://www.gnu.org/software/bash/manual/bash.html#Redirections)

---

<a id="sh1-11"></a>

#### SH1.11 · ★★ · What is the difference between a subshell, `source` and `exec`?

> **SHORT ANSWER**
>
> **A subshell `( ... )` or a script run as a command is a child process: its variables and `cd` do not affect the parent.** **`source file` (or `. file`) runs the commands in the current shell,** so it can set variables, functions and the directory. **`exec cmd` replaces the current shell process with `cmd`;** nothing after it runs.
>
> Only exported variables (`export VAR`) are passed to children.

**DETAILED ANSWER**

Typical uses: `source` for loading configuration or an environment file; a subshell to change directory or options temporarily; `exec` at the end of a container entrypoint so the application becomes PID 1 and receives signals directly.

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

x=1
( x=2; cd / )
check "$x" "1"                                 # subshell changes are lost
start=$PWD
dir=$(mktemp -d)
( cd "$dir" ); check "$PWD" "$start"           # cd in a subshell does not leak
printf 'y=from-file\n' > "$dir/env.sh"
source "$dir/env.sh"
check "$y" "from-file"                         # source runs in the current shell
export EXPORTED=yes
unexported=no
check "$("$BASH" -c 'echo "$EXPORTED-${unexported:-unset}"')" "yes-unset"   # only exported variables reach children
check "$("$BASH" -c 'exec echo replaced; echo not-reached')" "replaced"
rm -rf "$dir"
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- Why does a script that sets `PATH` not change my shell? It ran as a child. Use `source`.
- What does `exec` do to traps? The shell is gone, so its traps are gone too.

**See also:** [SH1.1](#sh1-1) · [SH1.12](#sh1-12)

**Read more:** [GNU Bash manual: Bourne Shell Builtins](https://www.gnu.org/software/bash/manual/bash.html#Bourne-Shell-Builtins)

---

<a id="sh1-12"></a>

#### SH1.12 · ★★★ · How do you clean up with `trap`?

> **SHORT ANSWER**
>
> **`trap 'commands' EXIT` runs the commands whenever the script exits** (normal end, `exit`, a failure under `set -e`, or after a handled signal). Create temporary files with `mktemp` and remove them in the trap.
>
> **Also trap `INT` and `TERM` to exit cleanly** (`trap 'exit 130' INT TERM`), so the `EXIT` trap runs. `SIGKILL` cannot be trapped.

**DETAILED ANSWER**

Quote the trap command in single quotes so variables are read when it runs, not when it is set. Set the trap right after creating the resource, and keep the cleanup idempotent. A trap on `ERR` prints where a command failed. Traps are not inherited by subshells unless `set -E` (for `ERR`) or the subshell sets its own.

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

out=$("$BASH" -c '
  tmp=$(mktemp -d)
  trap '\''rm -rf "$tmp"'\'' EXIT
  echo "$tmp"
  exit 3
')
rc=$?
check "$rc" "3"                                  # the exit code survives the trap
[ -n "$out" ] && [ ! -e "$out" ] || { echo "FAIL: temp dir still exists"; exit 1; }

log=$("$BASH" -c 'trap "echo cleaned" EXIT; trap "exit 130" TERM; kill -TERM $$; sleep 1')
check "$log" "cleaned"                           # TERM led to exit, which ran the EXIT trap
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- Can the trap change the exit code? Only if it calls `exit n` itself; otherwise the original code is kept.
- Why not clean up at the end of the script? An error or a signal would skip it.

**Watch out.** `trap "rm -rf $tmp" EXIT` with double quotes expands `$tmp` immediately: if it was empty, you run `rm -rf ""`; if it was `/`, worse. Use single quotes and set `tmp` first.

**See also:** [SH1.6](#sh1-6) · [SH1.11](#sh1-11)

**Read more:** [GNU Bash manual: Bourne Shell Builtins (trap)](https://www.gnu.org/software/bash/manual/bash.html#index-trap) · [Greg's wiki: SignalTrap](https://mywiki.wooledge.org/SignalTrap)

---

<a id="sh1-13"></a>

#### SH1.13 · ★★ · How do you parse options with `getopts` and `shift`?

> **SHORT ANSWER**
>
> **`getopts "ab:" opt` loops over short options: `b:` means `-b` takes a value (in `$OPTARG`); `$OPTIND` is the index of the next argument.** After the loop, `shift $((OPTIND - 1))` leaves only the positional arguments.
>
> `getopts` handles short options only. For long options write a `case` loop over `"$1"` with `shift`, or use `getopt` (the GNU one is not on macOS).

**DETAILED ANSWER**

Add a leading colon (`":ab:"`) for silent error handling so you can print your own message for `?` (unknown option) and `:` (missing value). Always print usage on bad input and exit with status 2.

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

parse() {
    local OPTIND opt verbose=0 name=""
    while getopts ":vn:" opt; do
        case $opt in
            v) verbose=1 ;;
            n) name=$OPTARG ;;
            \?) echo "bad option -$OPTARG"; return 2 ;;
            :) echo "missing value for -$OPTARG"; return 2 ;;
        esac
    done
    shift $((OPTIND - 1))
    echo "verbose=$verbose name=$name rest=$*"
}
check "$(parse -v -n ann file1 file2)" "verbose=1 name=ann rest=file1 file2"
check "$(parse file1)" "verbose=0 name= rest=file1"
check "$(parse -x)" "bad option -x"
check "$(parse -n)" "missing value for -n"
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- Why `local OPTIND`? So that calling the function twice starts from the first argument.
- What about `--help`? Handle it before `getopts` with a plain `if`.

**See also:** [SH1.8](#sh1-8)

**Read more:** [GNU Bash manual: getopts](https://www.gnu.org/software/bash/manual/bash.html#index-getopts) · [Greg's wiki: BashFAQ 035, option parsing](https://mywiki.wooledge.org/BashFAQ/035)

---

<a id="sh1-14"></a>

#### SH1.14 · ★ · How do you debug a script, and why use `printf` instead of `echo`?

> **SHORT ANSWER**
>
> **`bash -n script.sh` checks the syntax without running; `set -x` (or `bash -x script.sh`) prints every command after expansion;** set `PS4='+ ${BASH_SOURCE}:${LINENO}: '` to see file and line. Run ShellCheck on every script.
>
> **Use `printf '%s\n' "$x"` instead of `echo "$x"`:** `echo` interprets `-n` and escape sequences differently across shells and platforms. `command -v tool` checks that a dependency exists.

**DETAILED ANSWER**

Other helps: `set -o xtrace` only around the suspect block (`set -x; ...; set +x`), `trap 'echo line $LINENO' ERR`, and `shellcheck` in CI. Check dependencies at the top: `command -v jq >/dev/null || { echo "jq is required" >&2; exit 1; }`. Send errors to stderr (`>&2`).

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

check "$(printf '%s\n' "-n")" "-n"                        # printf prints it literally
trace=$("$BASH" -c 'PS4="+ line ${LINENO}: "; set -x; x=1' 2>&1)
case $trace in *"+ line "*": x=1"*) ;; *) echo "FAIL: trace was '$trace'"; exit 1;; esac   # the exact number differs by bash version
command -v ls >/dev/null || exit 1
command -v no-such-tool-xyz >/dev/null 2>&1 && exit 1
printf 'echo "unterminated\n' > bad.sh
"$BASH" -n bad.sh 2>/dev/null && exit 1                   # -n finds the syntax error without running
echo ok
```
*tested: compiled and run*

**Follow-ups to expect**

- How do you find where a script spends time? `set -x` with a timestamp in `PS4`, or `time` on each step.
- ShellCheck false positives? Disable one with a `# shellcheck disable=SCxxxx` comment and a reason.

**See also:** [SH1.2](#sh1-2)

**Read more:** [ShellCheck wiki](https://www.shellcheck.net/wiki/) · [GNU Bash manual: Bash Features, debugging](https://www.gnu.org/software/bash/manual/bash.html#The-Set-Builtin)

---

<a id="sh1-15"></a>

#### SH1.15 · ★★ · How do bash 3.2 on macOS and bash 5 on Linux, and BSD and GNU tools, differ?

> **SHORT ANSWER**
>
> **macOS ships bash 3.2 and BSD versions of the standard tools; most Linux servers have bash 5 and GNU tools.** Bash 3.2 lacks associative arrays, `mapfile`, `${var,,}` and `|&`. The tools differ in options: `sed -i ''` (BSD) versus `sed -i` (GNU), `date -v` versus `date -d`, `readlink -f` (GNU only), `grep -P` (GNU only), `stat -f` versus `stat -c`, `xargs -r` (GNU only).
>
> **Say which platform you target and test there,** or stick to POSIX options, or require `gnu` tools explicitly (Homebrew `coreutils`).

**DETAILED ANSWER**

Strategies: write for Linux (what production uses) and test in a Linux container; use `command -v` to detect GNU variants (`gsed`, `gdate`); avoid `echo -e`; use `printf`; avoid bash-only features if the script must run with `sh`. Interview answers should name the difference: "On a Mac I would use `sed -i ''`, in the container `sed -i`".

```bash
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

check "$(printf 'a-b\n' | sed 's/-/_/')" "a_b"             # portable sed: no -i, so it works on BSD and GNU
printf 'one\ntwo\n' > f.txt
sed 's/one/1/' f.txt > f.new && mv f.new f.txt             # portable "in-place" edit
check "$(head -1 f.txt)" "1"
check "$(printf '%s\n' 3 1 2 | sort -n | tr '\n' ' ')" "1 2 3 "   # sort -n, tr: both platforms
(( BASH_VERSINFO[0] >= 3 )) || exit 1
echo ok
```
*tested: compiled and run*

```bash
# GNU and bash 4+ only: these fail or behave differently on macOS
sed -i 's/old/new/' file.txt          # BSD needs: sed -i '' 's/old/new/' file.txt
date -d "yesterday" +%F               # BSD: date -v-1d +%F
readlink -f ./relative/path           # BSD: no -f
grep -oP '\d+(?=ms)' app.log          # BSD grep has no -P
```

**Follow-ups to expect**

- Install GNU tools on a Mac? `brew install coreutils gnu-sed grep findutils`; they appear as `g`-prefixed commands (`gsed`) unless you change `PATH`.
- Is Alpine Linux the same? It uses BusyBox: another subset of options and `ash`, not bash, by default.

**Watch out.** A pipeline copied from Stack Overflow that works on your Mac may silently do something else in the CI container.

**See also:** [SH1.9](#sh1-9) · [SH1.14](#sh1-14)

**Read more:** [GNU Bash manual: Bash Features](https://www.gnu.org/software/bash/manual/bash.html) · [POSIX Shell Command Language](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html)

<a id="sh1-practice"></a>

### Practice

**Exercise 1: a safe script template (20 minutes).** Write a template with the shebang, `set -euo pipefail`, a `die` function, a dependency check, a `usage`, a `mktemp -d` with an `EXIT` trap and a `getopts` loop. Done when `shellcheck` reports nothing and a failing step still removes the temporary directory.

**Exercise 2: fix a broken script (25 minutes).** Take a script with unquoted variables, `for f in $(ls)`, `cat file | while read` and `echo -e`. Fix each, and write one test for a file name with a space. Done when it works for `my file.txt` and for an empty directory.

**Exercise 3: remove the pipeline subshell (15 minutes).** Rewrite a loop that counts lines in a pipeline so the count survives, using a here-string and then process substitution. Done when you can explain both in one sentence.

<a id="sh1-reading"></a>

### Further reading

- [GNU Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) - the definition of every feature used here
- [Greg's Wiki: BashFAQ](https://mywiki.wooledge.org/BashFAQ) - answers to the questions people actually ask, with pitfalls
- [Greg's Wiki: BashPitfalls](https://mywiki.wooledge.org/BashPitfalls) - the classic mistakes, one by one
- [ShellCheck wiki](https://www.shellcheck.net/wiki/) - every warning explained, with the fix
- [POSIX Shell Command Language](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html) - the portable subset

---

<a id="keyword-index"></a>

## Keyword index

[↑ Contents](#contents)

#### A

**and or** — [SH1.6](#sh1-6)

**argument passing** — [SH1.8](#sh1-8)

**arguments** — [SH1.8](#sh1-8)

**arithmetic** — [SH1.4](#sh1-4)

**associative array** — [SH1.9](#sh1-9)

#### B

**basename** — [SH1.3](#sh1-3)

**bash -n** — [SH1.14](#sh1-14)

**bash 3.2** — [SH1.9](#sh1-9) · [SH1.15](#sh1-15)

**bash arrays** — [SH1.9](#sh1-9)

**bsd** — [SH1.15](#sh1-15)

#### C

**cd** — [SH1.11](#sh1-11)

**child process** — [SH1.11](#sh1-11)

**cleanup** — [SH1.12](#sh1-12)

**command -v** — [SH1.14](#sh1-14)

**command line arguments** — [SH1.13](#sh1-13)

**command substitution** — [SH1.7](#sh1-7) · [SH1.10](#sh1-10)

**conditional** — [SH1.4](#sh1-4)

#### D

**date** — [SH1.15](#sh1-15)

**debugging** — [SH1.14](#sh1-14)

**declare -a** — [SH1.9](#sh1-9)

**default value** — [SH1.3](#sh1-3)

**dollar at** — [SH1.8](#sh1-8)

**dollar question mark** — [SH1.6](#sh1-6)

**dollar star** — [SH1.8](#sh1-8)

**double brackets** — [SH1.4](#sh1-4)

**double quotes** — [SH1.2](#sh1-2)

#### E

**echo** — [SH1.14](#sh1-14)

**env bash** — [SH1.1](#sh1-1)

**environment** — [SH1.11](#sh1-11)

**err trap** — [SH1.12](#sh1-12)

**errexit** — [SH1.7](#sh1-7)

**exec** — [SH1.11](#sh1-11)

**executable** — [SH1.1](#sh1-1)

**exit** — [SH1.6](#sh1-6)

**exit code** — [SH1.6](#sh1-6)

**exit status** — [SH1.6](#sh1-6)

**exit trap** — [SH1.12](#sh1-12)

**expansion** — [SH1.9](#sh1-9)

**export** — [SH1.11](#sh1-11)

#### F

**file tests** — [SH1.4](#sh1-4)

#### G

**getopts** — [SH1.13](#sh1-13)

**globbing** — [SH1.2](#sh1-2)

**gnu coreutils** — [SH1.15](#sh1-15)

**grep -p** — [SH1.15](#sh1-15)

#### H

**here document** — [SH1.10](#sh1-10)

**here string** — [SH1.10](#sh1-10)

**here-string** — [SH1.5](#sh1-5)

**heredoc** — [SH1.10](#sh1-10)

#### I

**ifs** — [SH1.2](#sh1-2) · [SH1.5](#sh1-5)

**indexed array** — [SH1.9](#sh1-9)

**interpreter** — [SH1.1](#sh1-1)

#### L

**last line** — [SH1.5](#sh1-5)

**local** — [SH1.7](#sh1-7)

#### M

**macos** — [SH1.15](#sh1-15)

**mapfile** — [SH1.9](#sh1-9)

**mktemp** — [SH1.12](#sh1-12)

#### N

**nounset** — [SH1.7](#sh1-7)

#### O

**optarg** — [SH1.13](#sh1-13)

**optind** — [SH1.13](#sh1-13)

**option parsing** — [SH1.13](#sh1-13)

#### P

**parameter expansion** — [SH1.3](#sh1-3)

**pipefail** — [SH1.7](#sh1-7)

**pipeline subshell** — [SH1.5](#sh1-5)

**pipestatus** — [SH1.6](#sh1-6)

**portability** — [SH1.1](#sh1-1) · [SH1.15](#sh1-15)

**positional parameters** — [SH1.8](#sh1-8)

**printf** — [SH1.14](#sh1-14)

**process substitution** — [SH1.5](#sh1-5) · [SH1.10](#sh1-10)

**ps4** — [SH1.14](#sh1-14)

#### Q

**quoting** — [SH1.2](#sh1-2) · [SH1.8](#sh1-8)

#### R

**read -r** — [SH1.5](#sh1-5)

**readlink** — [SH1.15](#sh1-15)

**redirection** — [SH1.10](#sh1-10)

**regex match** — [SH1.4](#sh1-4)

**remove prefix** — [SH1.3](#sh1-3)

**remove suffix** — [SH1.3](#sh1-3)

**return** — [SH1.6](#sh1-6)

#### S

**script** — [SH1.1](#sh1-1)

**sed -i** — [SH1.15](#sh1-15)

**set -e** — [SH1.7](#sh1-7)

**set -x** — [SH1.14](#sh1-14)

**shebang** — [SH1.1](#sh1-1)

**shellcheck** — [SH1.14](#sh1-14)

**shift** — [SH1.8](#sh1-8) · [SH1.13](#sh1-13)

**sigint** — [SH1.12](#sh1-12)

**signals** — [SH1.12](#sh1-12)

**sigterm** — [SH1.12](#sh1-12)

**source** — [SH1.11](#sh1-11)

**spaces in file names** — [SH1.2](#sh1-2)

**strict mode** — [SH1.7](#sh1-7)

**string comparison** — [SH1.4](#sh1-4)

**string length** — [SH1.3](#sh1-3)

**subshell** — [SH1.7](#sh1-7) · [SH1.11](#sh1-11)

**substitution** — [SH1.3](#sh1-3)

#### T

**test** — [SH1.4](#sh1-4)

**trap** — [SH1.12](#sh1-12)

#### U

**unquoted variable** — [SH1.2](#sh1-2)

**usage** — [SH1.13](#sh1-13)

#### V

**variable scope** — [SH1.11](#sh1-11)

#### W

**while read** — [SH1.5](#sh1-5)

**word splitting** — [SH1.2](#sh1-2)
