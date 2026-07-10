# Python `os` and `subprocess` Explanation

## 1. Importing modules

``` python
import os
import subprocess
```

-   `os` lets Python interact with the operating system.
-   `subprocess` lets Python run external programs and system commands.
    It is the recommended replacement for `os.system()`.

------------------------------------------------------------------------

## Exercise 1

``` python
os.system("ls")
```

Runs the `ls` command, which lists files and folders in the current
directory.

Example output:

``` text
README.md
app.py
images
notes.txt
```

> `os.system()` works, but `subprocess` is generally safer and more
> flexible.

------------------------------------------------------------------------

## Exercise 2

``` python
subprocess.run(["ls"])
```

Does the same thing as `os.system("ls")`.

The list means:

-   First item: program to run (`ls`)
-   Remaining items: arguments (none in this case)

Equivalent terminal command:

``` bash
ls
```

------------------------------------------------------------------------

## Exercise 3

``` python
subprocess.run(["ls", "-l"])
```

Runs:

``` bash
ls -l
```

The `-l` option displays a detailed (long) listing.

Example:

``` text
-rw-r--r-- 1 user staff 500 Jul 8 README.md
-rw-r--r-- 1 user staff 230 Jul 8 app.py
```

This shows: - File permissions - Owner - File size - Last modified
date - File name

------------------------------------------------------------------------

## Exercise 4

``` python
subprocess.run(["ls", "-l", "README.md"])
```

Runs:

``` bash
ls -l README.md
```

Instead of listing everything, it displays information for only
`README.md`.

------------------------------------------------------------------------

## Exercise 5

``` python
command = "uname"
commandArgument = "-a"

print(f"Gathering system information with command: {command} {commandArgument}")

subprocess.run([command, commandArgument])
```

Variables are used to store the command and its argument.

This becomes:

``` bash
uname -a
```

`uname -a` prints system information such as: - Operating system -
Kernel version - Computer architecture - Hostname

------------------------------------------------------------------------

## Exercise 6

``` python
command = "ps"
commandArgument = "-x"

print(f"Gathering active process information with command: {command} {commandArgument}")

subprocess.run([command, commandArgument])
```

This runs:

``` bash
ps -x
```

`ps` stands for **Process Status**.

It displays the currently running processes.

Example:

``` text
PID TTY TIME CMD
1234 ?? 0:00 python
5678 ?? 0:01 chrome
7890 ?? 0:00 vscode
```

------------------------------------------------------------------------

# Why does `subprocess.run()` use a list?

Examples:

``` python
subprocess.run(["ls"])
subprocess.run(["ls", "-l"])
subprocess.run(["uname", "-a"])
subprocess.run(["git", "status"])
subprocess.run(["python", "app.py"])
```

Rule:

-   First item = program to execute.
-   Remaining items = arguments passed to that program.

For example:

``` python
subprocess.run(["git", "status"])
```

is equivalent to:

``` bash
git status
```

------------------------------------------------------------------------

# Windows Equivalents

  Linux/macOS   Windows
  ------------- --------------
  `ls`          `dir`
  `uname -a`    `systeminfo`
  `ps -x`       `tasklist`

------------------------------------------------------------------------

# Overall Flow

``` text
Python Program
       │
       ▼
subprocess.run(["ls", "-l"])
       │
       ▼
Operating System
       │
       ▼
Runs command:
ls -l
       │
       ▼
Displays the output in the terminal
```

## Summary

`subprocess.run()` allows Python to execute external programs. The first
element in the list is always the program to run, while the remaining
elements are its command-line arguments.
