import os
import subprocess

# Exercise 1: os.system
os.system("ls")

# Exercise 2: subprocess.run with one argument
subprocess.run(["ls"])

# Exercise 3: subprocess.run with two arguments
subprocess.run(["ls", "-l"])

# Exercise 4: subprocess.run with three arguments
subprocess.run(["ls", "-l", "README.md"])

# Exercise 5: Retrieving system information
command = "uname"
commandArgument = "-a"
print(f'Gathering system information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])

# Exercise 6: Retrieving information about active processes
command = "ps"
commandArgument = "-x"
print(f'Gathering active process information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])