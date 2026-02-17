"""Simple environment checker for this project.
Run this inside the venv to print package versions and any import errors.
"""
import importlib
import sys

packages = [
    'sys', 'platform', 'numpy', 'cv2', 'flask', 'PIL', 'pyttsx3', 'keras', 'tensorflow', 'cvzone', 'enchant'
]

print(f"Python: {sys.executable} {sys.version}")

for pkg in packages:
    try:
        module = importlib.import_module(pkg)
        ver = getattr(module, '__version__', None)
        print(f"{pkg}: OK, version={ver}")
    except Exception as e:
        print(f"{pkg}: FAILED to import ({e})")

print('\nHints:')
print('- If numpy import fails with a C-extension error, the installed numpy wheel may not match your Python version.')
print("- Recommended: use Python 3.9 or 3.10 (as project README suggests Python 3.9.5).\n")
print('Exit status: 0 if no failures.')
