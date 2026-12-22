import subprocess, sys
from pathlib import Path
R = Path(__file__).parent.parent
def run(*a): return subprocess.run([sys.executable, str(R/'src'/'check.py'), *a]).returncode
def test_normal(): assert run() == 0
def test_abnormal(): assert run(str(R/'data'/'original'/'combo_evaluation_all.xlsx')) == 1
if __name__ == '__main__':
    test_normal(); test_abnormal(); print('通過')
