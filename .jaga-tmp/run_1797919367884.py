import subprocess, os
os.chdir(r"C:\Users\josea\JAGA-cortex-omniroute-voz\JAGA-cortex-omniroute\JAGA\workspace")
subprocess.run(["git", "add", "."], capture_output=True)
subprocess.run(["git", "commit", "-m", "Initial commit"], capture_output=True)
print(subprocess.run(["git", "push", "-u", "origin", "master"], capture_output=True, text=True).stdout)
print(subprocess.run(["git", "push", "-u", "origin", "main"], capture_output=True, text=True).stdout)
