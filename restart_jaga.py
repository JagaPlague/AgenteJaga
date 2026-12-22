import subprocess
import os
import sys
import time

def restart():
    # Path to the start script (it's in the parent directory of the parent directory of workspace)
    # Actually, workspace is inside JAGA/
    # So parent is JAGA/
    start_script = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Start-JAGA.cmd")
    
    print(f"Ejecutando: {start_script}")
    
    # Start the new process
    subprocess.Popen([start_script], shell=True)
    
    # Exit the current process
    print("Reiniciando JAGA...")
    os._exit(0)

if __name__ == "__main__":
    restart()
