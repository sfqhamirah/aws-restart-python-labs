# Output Explanation for `python3 sys-admin.py`

## Command Run

``` bash
python3 sys-admin.py
```

------------------------------------------------------------------------

## Output

### 1. `os.system("ls")`

``` text
hello-world.py  sys-admin.py
```

Lists the files in the current directory.

Current files:

-   `hello-world.py`
-   `sys-admin.py`

------------------------------------------------------------------------

### 2. `subprocess.run(["ls"])`

``` text
hello-world.py  sys-admin.py
```

Performs the same task as `os.system("ls")`.

------------------------------------------------------------------------

### 3. `subprocess.run(["ls", "-l"])`

``` text
total 8
-rw-r--r--. 1 ec2-user ec2-user 324 Jul 7 13:45 hello-world.py
-rw-r--r--. 1 ec2-user ec2-user 751 Jul 10 13:18 sys-admin.py
```

Shows a detailed listing including:

-   File permissions
-   Owner
-   Group
-   File size
-   Last modified date
-   File name

------------------------------------------------------------------------

### 4. `subprocess.run(["ls", "-l", "README.md"])`

``` text
ls: cannot access 'README.md': No such file or directory
```

This happens because there is no `README.md` file in the current
directory.

Current files are:

-   `hello-world.py`
-   `sys-admin.py`

To fix it:

``` python
subprocess.run(["ls", "-l", "hello-world.py"])
```

or create a README file:

``` bash
touch README.md
```

------------------------------------------------------------------------

### 5. `uname -a`

``` text
Linux ip-10-0-1-185.us-west-2.compute.internal ...
```

Displays system information such as:

-   Operating system
-   Hostname
-   Kernel version
-   Processor architecture

------------------------------------------------------------------------

### 6. `ps -x`

``` text
PID TTY STAT TIME COMMAND
...
4943 python3 sys-admin.py
4949 ps -x
```

Shows the currently running processes.

Column meanings:

  Column    Description
  --------- -----------------
  PID       Process ID
  TTY       Terminal
  STAT      Process state
  TIME      CPU time used
  COMMAND   Running command

The line containing `python3 sys-admin.py` is your script, and `ps -x`
appears because it is running when the process list is generated.

------------------------------------------------------------------------

## Summary

Your script executed successfully.

The only message that is not a successful result is:

``` text
ls: cannot access 'README.md': No such file or directory
```

This is expected because `README.md` does not exist in your current
directory.
