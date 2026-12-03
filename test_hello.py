import subprocess
import sys

def test_hello();
  result = subprocess.run(
    [sys.executable , "hellomsg.py"],
    capture_output = True,
    text=True
  )

assert result.returncode ==0
assert result.stdout.strip() == "Hello,Starting my Python - Git Task here"
