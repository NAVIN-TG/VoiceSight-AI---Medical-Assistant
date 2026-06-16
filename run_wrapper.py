import subprocess
import sys
import os

print("Starting gradio_app.py via wrapper...", flush=True)

# Run gradio_app.py and redirect stdout/stderr to output.log
with open("output.log", "w", encoding="utf-8") as f:
    process = subprocess.Popen(
        [os.path.join(".venv", "Scripts", "python"), "gradio_app.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1
    )
    
    # Read output line by line and write to both console and file
    for line in process.stdout:
        sys.stdout.write(line)
        sys.stdout.flush()
        f.write(line)
        f.flush()

process.wait()
