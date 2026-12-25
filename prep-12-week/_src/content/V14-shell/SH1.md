# SH1 · Bash fundamentals
RATING: 2
DEPTH: Shell questions come up in senior backend interviews as log-parsing tasks and as "what does this line do?". Know quoting, exit codes, set -euo pipefail and trap well (those are the three-star questions); the rest at the level of one clear paragraph.

## Notes
Bash reads a line, splits it into words, expands what it finds (variables, globs, command substitution), and only then runs the command. Almost every shell bug comes from forgetting that unquoted expansions are split into words and globbed again. The second source of bugs is exit codes: every command returns a number, zero means success, and bash only stops on failure if you ask it to.

### How bash processes a command line
1. Read the line and split it into tokens, respecting quotes.
2. Expand: braces, tilde, parameters and variables, command substitution, arithmetic.
3. Word splitting on `$IFS` (space, tab, newline) for unquoted results.
4. Pathname expansion (globbing: `*`, `?`, `[...]`) for unquoted words.
5. Run the command and collect its exit status in `$?`.

### Quoting cheat table
| Form | Result | Use |
|---|---|---|
| `"$x"` | one word, no globbing | almost always |
| `$x` | split on whitespace, then globbed | almost never |
| `'text $x'` | literal text | regular expressions, `awk` programs |
| `"$(cmd)"` | output of `cmd` as one word | capturing output |
| `"$@"` | each argument as its own word | passing arguments on |
| `"$*"` | all arguments as one word | joining with the first `IFS` character |

### Exit status cheat table
| Value | Meaning |
|---|---|
| 0 | success |
| 1 to 125 | the command's own failure codes (`grep` uses 1 for "no match", 2 for an error) |
| 126, 127 | found but not executable; command not found |
| 128 + n | killed by signal n (130 is Ctrl-C, 137 is `kill -9`) |

### macOS and Linux
macOS ships bash 3.2 (from 2007) and BSD tools; Linux servers have bash 5 and GNU tools. Associative arrays, `mapfile` and `${var,,}` need bash 4 or later. This volume marks such examples `bash linux`: they are only syntax-checked here.

WATCH: A script that "works on my Mac" may fail on Linux (GNU `sed -i` takes no suffix, BSD `sed -i` needs one) and the other way round. Say which one you target.

CHEAT:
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

## Questions
### 1. ★★ Why start a script with `#!/usr/bin/env bash`, and how does bash run a script?
KEYWORDS: shebang, env bash, interpreter, portability, executable, script
> **The first line (the shebang) tells the kernel which interpreter runs the file.** `#!/usr/bin/env bash` finds `bash` on the `PATH`, so it works where bash is not in `/bin` (macOS with a newer bash from Homebrew, NixOS, containers). `#!/bin/bash` pins the system bash.
> The file must be executable (`chmod +x`); `bash script.sh` ignores the shebang.

When you run `./script.sh` the kernel reads the shebang, starts the interpreter and passes the script path. A script run this way is a child process: it cannot change your shell's variables or directory (use `source` for that). The shebang is not needed for `sh script.sh` or `bash script.sh`. `#!/bin/sh` promises only POSIX features: on Debian `sh` is `dash`, which has no `[[ ]]`, arrays or `local -n`.

**Follow-ups to expect**
- `env bash` versus `/bin/bash`? `env` follows the user's `PATH` (flexible, slightly less predictable); `/bin/bash` is fixed. Pick one on purpose.
- Why `chmod +x`? Without the execute bit the kernel refuses to run it directly ("Permission denied").

SEE: SH1.11
READ: [GNU Bash manual: Shell scripts](https://www.gnu.org/software/bash/manual/bash.html#Shell-Scripts)

### 2. ★★★ Why do you quote variables, and what happens if you do not?
KEYWORDS: quoting, word splitting, globbing, ifs, unquoted variable, double quotes, spaces in file names
> **Unquoted expansions are split into words on whitespace and then expanded as globs.** A file name with a space becomes two arguments, and a value such as `*` expands to every file in the directory. `"$var"` keeps it as exactly one word.
> **Quote every `$var`, `$(cmd)` and `$@`.** Leave quotes off only when you want splitting, and then say so in a comment.

`rm $file` with `file="my report.txt"` runs `rm my report.txt`, which tries to delete two files. With `file="*"` it deletes everything in the directory. Single quotes stop all expansion, which you want for regular expressions and `awk` programs. Inside `[[ ]]` the left side needs no quotes, but quote the right side of `==` if you want a literal match instead of a pattern.

```bash run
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

**Follow-ups to expect**
- When do you not quote? Inside `(( ))`, in assignments (`a=$b` is safe), and in `[[ ]]` on the left side.
- What is `IFS`? The set of characters used for word splitting. Setting `IFS=` (empty) in `read` keeps leading spaces.

WATCH: ShellCheck reports unquoted expansions as SC2086. Treat it as an error.
SEE: SH1.3, SH1.8
READ: [Greg's wiki: Quotes](https://mywiki.wooledge.org/Quotes) · [ShellCheck SC2086](https://www.shellcheck.net/wiki/SC2086)

### 3. ★★ How does parameter expansion work (defaults, trimming, replacement, length)?
KEYWORDS: parameter expansion, default value, remove suffix, remove prefix, substitution, string length, basename
> **`${var:-default}` uses a default when `var` is unset or empty; `${var:?message}` aborts if it is missing.** `${var%suffix}` and `${var#prefix}` remove the shortest match from the end or the start (`%%` and `##` the longest). `${var/old/new}` replaces the first match, `${var//old/new}` all; `${#var}` is the length; `${var:2:3}` is a substring.
> They run inside the shell, with no extra process, so they beat `basename`, `sed` and `cut` in loops.

Common idioms: `${file%.txt}` strips the extension; `${path##*/}` is the base name; `${path%/*}` is the directory; `${1:?usage: script FILE}` makes a required argument. `${var:=default}` also assigns the default.

```bash run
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

**Follow-ups to expect**
- `:-` or `-`? `${v:-x}` also replaces an empty value; `${v-x}` only an unset one.
- Case conversion `${v^^}`? Bash 4 and later only (not on macOS bash 3.2).

SEE: SH1.2
READ: [GNU Bash manual: Shell Parameter Expansion](https://www.gnu.org/software/bash/manual/bash.html#Shell-Parameter-Expansion)

### 4. ★★ What is the difference between `[ ]`, `[[ ]]` and `(( ))`, and which tests exist?
KEYWORDS: test, double brackets, arithmetic, file tests, string comparison, regex match, conditional
> **`[ ]` is the POSIX `test` command: it needs quotes and uses `-eq`, `-lt` for numbers.** **`[[ ]]` is a bash keyword: no word splitting on variables, supports `&&`, `||`, pattern matching (`==` with `*`) and regex (`=~`).** **`(( ))` is arithmetic: `(( count > 3 ))` and `i++` with normal operators.**
> In bash scripts prefer `[[ ]]` for strings and files and `(( ))` for numbers; in `sh` scripts you must use `[ ]`.

Frequent tests: `-f file` (regular file), `-d dir`, `-e` (exists), `-s` (not empty), `-r -w -x` (permissions), `-z str` (empty), `-n str` (not empty). String `==` compares text (a pattern inside `[[ ]]` unless the right side is quoted), `-eq` compares numbers (`[ 10 -gt 9 ]`, while the string comparison `[[ 10 > 9 ]]` is false because `>` compares text).

```bash run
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

**Follow-ups to expect**
- Why does `[ $x = y ]` break when `x` is empty? It becomes `[ = y ]`, a syntax error. Quote it, or use `[[ ]]`.
- `-a` and `-o` inside `[ ]`? Avoid them; use `&&` and `||` between two tests.

WATCH: `(( ))` returns status 1 when the expression is 0, which kills a script under `set -e` (for example `(( count++ ))` when `count` is 0).
SEE: SH1.7
READ: [GNU Bash manual: Conditional Constructs](https://www.gnu.org/software/bash/manual/bash.html#Conditional-Constructs)

### 5. ★★ What are the pitfalls of `while read` loops?
KEYWORDS: while read, pipeline subshell, ifs, read -r, last line, here-string, process substitution
> **A loop at the end of a pipeline runs in a subshell, so variables it changes are lost afterwards.** Feed it from a here-string, a file (`done < file`) or process substitution (`done < <(cmd)`) instead.
> **Always write `while IFS= read -r line`:** `-r` stops backslash processing, and `IFS=` keeps leading and trailing spaces. A last line without a newline is skipped unless you also test `|| [ -n "$line" ]`.

```bash run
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

**Follow-ups to expect**
- Why is `for line in $(cat file)` wrong? It splits on every whitespace and globs. Use `while read`.
- Reading from a command that also reads stdin (`ssh`, `ffmpeg`) inside the loop eats the input: give it `< /dev/null`.

WATCH: Bash 4.2 and later can run the last element of a pipeline in the current shell with `shopt -s lastpipe` (when job control is off); do not depend on it.
SEE: SH1.9
READ: [Greg's wiki: BashFAQ 001, how to read a file line by line](https://mywiki.wooledge.org/BashFAQ/001)

### 6. ★★★ How do exit codes work, and what is the difference between `return` and `exit`?
KEYWORDS: exit code, exit status, return, exit, dollar question mark, and or, pipestatus
> **Every command returns an exit status 0 to 255; zero means success.** `$?` holds the last one. `if`, `&&` and `||` test it. `return n` leaves a function, `exit n` leaves the whole shell (or subshell).
> **In a pipeline the status is the last command's, unless `set -o pipefail` is on;** `${PIPESTATUS[@]}` holds all of them.

Conventions: 0 success, 1 general error, 2 misuse, 126 not executable, 127 not found, 128 + n killed by signal n. `grep` returns 1 for "no match", which is not an error: handle it explicitly. A function's status is its last command's, unless you `return`. Capture the status right away, because the next command overwrites `$?`.

```bash run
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

**Follow-ups to expect**
- What does `command || true` do? It forces success, to ignore an expected failure.
- Your script's own exit code? The last command's status, or whatever you pass to `exit`. Make it meaningful for callers and CI.

SEE: SH1.7, SH1.12
READ: [GNU Bash manual: Exit Status](https://www.gnu.org/software/bash/manual/bash.html#Exit-Status)

### 7. ★★★ What does `set -euo pipefail` do, and where does it fail?
KEYWORDS: set -e, errexit, nounset, pipefail, strict mode, local, subshell, command substitution
> **`-e` exits when a command fails, `-u` treats an unset variable as an error, and `-o pipefail` makes a pipeline fail if any command in it fails.** It catches many mistakes, but it is not a safety net.
> **Gaps:** `-e` is ignored in `if` conditions, in the left side of `&&` and `||`, and in `local x=$(failing)` (the status of `local` hides it). Failures in subshells and command substitutions may be lost, and `(( i++ ))` from 0 returns 1.

Why teams use it: without it a script keeps running after a failed `cd`, and then does `rm -rf *` in the wrong directory. Why it is not enough: you still have to handle failures you expect (`grep -q`, `diff`), and write explicit checks (`cd dir || exit 1`). Use `trap 'echo "failed at line $LINENO" >&2' ERR` to see where it stopped. Declare and assign separately: `local x; x=$(cmd)`.

```bash run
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

**Follow-ups to expect**
- Should every script use it? For scripts that must not continue after an error, yes, together with explicit handling. Interactive shells should not.
- Alternative? Explicit `|| exit 1` or a `die` function after each critical command.

WATCH: Copying `set -euo pipefail` into a script does not make it correct. Test the failure paths.
SEE: SH1.6, SH1.12
READ: [BashFAQ 105: why doesn't set -e do what I expected?](https://mywiki.wooledge.org/BashFAQ/105) · [GNU Bash manual: The Set Builtin](https://www.gnu.org/software/bash/manual/bash.html#The-Set-Builtin)

### 8. ★★ What is the difference between `$@` and `$*`?
KEYWORDS: positional parameters, dollar at, dollar star, arguments, quoting, shift, argument passing
> **`"$@"` expands to each argument as a separate word, exactly as given; `"$*"` joins them into one word with the first character of `IFS`.** Unquoted, both are split again on whitespace and globbed, so both break arguments that contain spaces.
> **Pass arguments on with `"$@"`.** Use `"$*"` only to build one string, for example for a log message.

`$#` is the number of arguments, `shift` removes the first one, `$1` to `$9` and `${10}` are the individual ones. `"${@:2}"` means "all but the first".

```bash run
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

**Follow-ups to expect**
- How do you loop over arguments? `for arg in "$@"`, or simply `for arg` (it defaults to `"$@"`).
- Arguments with leading dashes? `--` marks the end of options.

SEE: SH1.2, SH1.13
READ: [GNU Bash manual: Special Parameters](https://www.gnu.org/software/bash/manual/bash.html#Special-Parameters)

### 9. ★★ How do arrays and associative arrays work, and why does macOS lack some of them?
KEYWORDS: bash arrays, associative array, declare -A, mapfile, bash 3.2, indexed array, expansion
> **Indexed arrays work in every bash: `arr=(a b c)`, `"${arr[@]}"` for all elements, `${#arr[@]}` for the count, `arr+=(d)` to append.** **Associative arrays (`declare -A`) and `mapfile`/`readarray` need bash 4 or later,** so they fail on macOS's bash 3.2.
> Quote `"${arr[@]}"`, or elements with spaces will split.

Use arrays to hold lists of arguments or file names safely instead of space-separated strings. For lookups on bash 3.2 use `case`, or two parallel arrays, or switch to a tool like `awk`. Bash arrays have no nesting.

```bash run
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

```bash linux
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

SEE: SH1.2, SH1.15
READ: [GNU Bash manual: Arrays](https://www.gnu.org/software/bash/manual/bash.html#Arrays)

### 10. ★★ What are here-documents, here-strings, command substitution and process substitution?
KEYWORDS: here document, here string, command substitution, process substitution, heredoc, redirection
> **A here-document (`<<EOF`) feeds a block of text to a command's stdin; a here-string (`<<<"text"`) feeds one string.** **Command substitution `$(cmd)` replaces itself with the command's output** (trailing newlines removed). **Process substitution `<(cmd)` gives a file name that reads the command's output,** so a command that needs a file can read a stream.
> Quote the delimiter (`<<'EOF'`) to stop variable expansion inside the text.

Use `<<-EOF` to strip leading tabs. Prefer `$(...)` to backticks: it nests and is clearer. Process substitution is how you diff two command outputs (`diff <(sort a) <(sort b)`) or loop without a pipeline subshell. It is a bash feature, not POSIX.

```bash run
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

**Follow-ups to expect**
- `$(( ))` versus `$( )`? The first is arithmetic, the second runs a command.
- Why not backticks? They do not nest cleanly and are hard to read.

SEE: SH1.5
READ: [GNU Bash manual: Redirections](https://www.gnu.org/software/bash/manual/bash.html#Redirections)

### 11. ★★ What is the difference between a subshell, `source` and `exec`?
KEYWORDS: subshell, source, exec, environment, child process, cd, export, variable scope
> **A subshell `( ... )` or a script run as a command is a child process: its variables and `cd` do not affect the parent.** **`source file` (or `. file`) runs the commands in the current shell,** so it can set variables, functions and the directory. **`exec cmd` replaces the current shell process with `cmd`;** nothing after it runs.
> Only exported variables (`export VAR`) are passed to children.

Typical uses: `source` for loading configuration or an environment file; a subshell to change directory or options temporarily; `exec` at the end of a container entrypoint so the application becomes PID 1 and receives signals directly.

```bash run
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

**Follow-ups to expect**
- Why does a script that sets `PATH` not change my shell? It ran as a child. Use `source`.
- What does `exec` do to traps? The shell is gone, so its traps are gone too.

SEE: SH1.1, SH1.12
READ: [GNU Bash manual: Bourne Shell Builtins](https://www.gnu.org/software/bash/manual/bash.html#Bourne-Shell-Builtins)

### 12. ★★★ How do you clean up with `trap`?
KEYWORDS: trap, exit trap, cleanup, mktemp, signals, sigterm, sigint, err trap
> **`trap 'commands' EXIT` runs the commands whenever the script exits** (normal end, `exit`, a failure under `set -e`, or after a handled signal). Create temporary files with `mktemp` and remove them in the trap.
> **Also trap `INT` and `TERM` to exit cleanly** (`trap 'exit 130' INT TERM`), so the `EXIT` trap runs. `SIGKILL` cannot be trapped.

Quote the trap command in single quotes so variables are read when it runs, not when it is set. Set the trap right after creating the resource, and keep the cleanup idempotent. A trap on `ERR` prints where a command failed. Traps are not inherited by subshells unless `set -E` (for `ERR`) or the subshell sets its own.

```bash run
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

**Follow-ups to expect**
- Can the trap change the exit code? Only if it calls `exit n` itself; otherwise the original code is kept.
- Why not clean up at the end of the script? An error or a signal would skip it.

WATCH: `trap "rm -rf $tmp" EXIT` with double quotes expands `$tmp` immediately: if it was empty, you run `rm -rf ""`; if it was `/`, worse. Use single quotes and set `tmp` first.
SEE: SH1.6, SH1.11
READ: [GNU Bash manual: Bourne Shell Builtins (trap)](https://www.gnu.org/software/bash/manual/bash.html#index-trap) · [Greg's wiki: SignalTrap](https://mywiki.wooledge.org/SignalTrap)

### 13. ★★ How do you parse options with `getopts` and `shift`?
KEYWORDS: getopts, option parsing, shift, optarg, optind, command line arguments, usage
> **`getopts "ab:" opt` loops over short options: `b:` means `-b` takes a value (in `$OPTARG`); `$OPTIND` is the index of the next argument.** After the loop, `shift $((OPTIND - 1))` leaves only the positional arguments.
> `getopts` handles short options only. For long options write a `case` loop over `"$1"` with `shift`, or use `getopt` (the GNU one is not on macOS).

Add a leading colon (`":ab:"`) for silent error handling so you can print your own message for `?` (unknown option) and `:` (missing value). Always print usage on bad input and exit with status 2.

```bash run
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

**Follow-ups to expect**
- Why `local OPTIND`? So that calling the function twice starts from the first argument.
- What about `--help`? Handle it before `getopts` with a plain `if`.

SEE: SH1.8
READ: [GNU Bash manual: getopts](https://www.gnu.org/software/bash/manual/bash.html#index-getopts) · [Greg's wiki: BashFAQ 035, option parsing](https://mywiki.wooledge.org/BashFAQ/035)

### 14. ★ How do you debug a script, and why use `printf` instead of `echo`?
KEYWORDS: set -x, ps4, debugging, printf, echo, command -v, shellcheck, bash -n
> **`bash -n script.sh` checks the syntax without running; `set -x` (or `bash -x script.sh`) prints every command after expansion;** set `PS4='+ ${BASH_SOURCE}:${LINENO}: '` to see file and line. Run ShellCheck on every script.
> **Use `printf '%s\n' "$x"` instead of `echo "$x"`:** `echo` interprets `-n` and escape sequences differently across shells and platforms. `command -v tool` checks that a dependency exists.

Other helps: `set -o xtrace` only around the suspect block (`set -x; ...; set +x`), `trap 'echo line $LINENO' ERR`, and `shellcheck` in CI. Check dependencies at the top: `command -v jq >/dev/null || { echo "jq is required" >&2; exit 1; }`. Send errors to stderr (`>&2`).

```bash run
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

**Follow-ups to expect**
- How do you find where a script spends time? `set -x` with a timestamp in `PS4`, or `time` on each step.
- ShellCheck false positives? Disable one with a `# shellcheck disable=SCxxxx` comment and a reason.

SEE: SH1.2
READ: [ShellCheck wiki](https://www.shellcheck.net/wiki/) · [GNU Bash manual: Bash Features, debugging](https://www.gnu.org/software/bash/manual/bash.html#The-Set-Builtin)

### 15. ★★ How do bash 3.2 on macOS and bash 5 on Linux, and BSD and GNU tools, differ?
KEYWORDS: macos, bash 3.2, bsd, gnu coreutils, portability, sed -i, date, readlink, grep -P
> **macOS ships bash 3.2 and BSD versions of the standard tools; most Linux servers have bash 5 and GNU tools.** Bash 3.2 lacks associative arrays, `mapfile`, `${var,,}` and `|&`. The tools differ in options: `sed -i ''` (BSD) versus `sed -i` (GNU), `date -v` versus `date -d`, `readlink -f` (GNU only), `grep -P` (GNU only), `stat -f` versus `stat -c`, `xargs -r` (GNU only).
> **Say which platform you target and test there,** or stick to POSIX options, or require `gnu` tools explicitly (Homebrew `coreutils`).

Strategies: write for Linux (what production uses) and test in a Linux container; use `command -v` to detect GNU variants (`gsed`, `gdate`); avoid `echo -e`; use `printf`; avoid bash-only features if the script must run with `sh`. Interview answers should name the difference: "On a Mac I would use `sed -i ''`, in the container `sed -i`".

```bash run
check() { [ "$1" = "$2" ] || { echo "FAIL: got '$1' want '$2'"; exit 1; }; }

check "$(printf 'a-b\n' | sed 's/-/_/')" "a_b"             # portable sed: no -i, so it works on BSD and GNU
printf 'one\ntwo\n' > f.txt
sed 's/one/1/' f.txt > f.new && mv f.new f.txt             # portable "in-place" edit
check "$(head -1 f.txt)" "1"
check "$(printf '%s\n' 3 1 2 | sort -n | tr '\n' ' ')" "1 2 3 "   # sort -n, tr: both platforms
(( BASH_VERSINFO[0] >= 3 )) || exit 1
echo ok
```

```bash linux
# GNU and bash 4+ only: these fail or behave differently on macOS
sed -i 's/old/new/' file.txt          # BSD needs: sed -i '' 's/old/new/' file.txt
date -d "yesterday" +%F               # BSD: date -v-1d +%F
readlink -f ./relative/path           # BSD: no -f
grep -oP '\d+(?=ms)' app.log          # BSD grep has no -P
```

**Follow-ups to expect**
- Install GNU tools on a Mac? `brew install coreutils gnu-sed grep findutils`; they appear as `g`-prefixed commands (`gsed`) unless you change `PATH`.
- Is Alpine Linux the same? It uses BusyBox: another subset of options and `ash`, not bash, by default.

WATCH: A pipeline copied from Stack Overflow that works on your Mac may silently do something else in the CI container.
SEE: SH1.9, SH1.14
READ: [GNU Bash manual: Bash Features](https://www.gnu.org/software/bash/manual/bash.html) · [POSIX Shell Command Language](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html)

## Practice
**Exercise 1: a safe script template (20 minutes).** Write a template with the shebang, `set -euo pipefail`, a `die` function, a dependency check, a `usage`, a `mktemp -d` with an `EXIT` trap and a `getopts` loop. Done when `shellcheck` reports nothing and a failing step still removes the temporary directory.

**Exercise 2: fix a broken script (25 minutes).** Take a script with unquoted variables, `for f in $(ls)`, `cat file | while read` and `echo -e`. Fix each, and write one test for a file name with a space. Done when it works for `my file.txt` and for an empty directory.

**Exercise 3: remove the pipeline subshell (15 minutes).** Rewrite a loop that counts lines in a pipeline so the count survives, using a here-string and then process substitution. Done when you can explain both in one sentence.

## Further reading
- [GNU Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html) - the definition of every feature used here
- [Greg's Wiki: BashFAQ](https://mywiki.wooledge.org/BashFAQ) - answers to the questions people actually ask, with pitfalls
- [Greg's Wiki: BashPitfalls](https://mywiki.wooledge.org/BashPitfalls) - the classic mistakes, one by one
- [ShellCheck wiki](https://www.shellcheck.net/wiki/) - every warning explained, with the fix
- [POSIX Shell Command Language](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/V3_chap02.html) - the portable subset
