from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    for task in sorted(root.glob("assignment_*")):
        print(f"\n=== {task.name} ===", flush=True)
        subprocess.run([sys.executable, str(task / "main.py")], cwd=task, check=True)
