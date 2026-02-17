Run instructions (Windows PowerShell)

1. Create and activate a virtual environment (recommended Python 3.9 or 3.10):

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1

2. Upgrade pip and install requirements:

    python -m pip install --upgrade pip
    pip install -r requirements.txt

3. If you see numpy C-extension import errors, try installing a compatible numpy wheel for your Python version, or use Python 3.9:

    # example to force a specific numpy version
    pip install numpy==1.23.5

4. Run the environment check (optional):

    python check_env.py

5. Start the web app:

    python app.py

6. Open http://localhost:5000 in your browser.

Notes:
- This project uses a webcam. Allow access in your OS and close other apps that use it.
- If `cvzone` fails to install, install its dependencies first: pip install mediapipe opencv-python
- If `pyenchant` fails, on Windows you may need to install Visual C++ redistributable or use conda to install enchant.
