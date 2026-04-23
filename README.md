# Eye Protection Monitor

A small Python app that uses a webcam to detect long periods without blinking and plays a voice reminder to rest your eyes.

## Requirements

- Python 3.10+
- A working webcam
- The facial landmark model file at `models/shape_predictor_68_face_landmarks.dat`

## Install

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```powershell
python main.py
```

Press `q` to quit the monitoring window.

## Notes

- `models/shape_predictor_68_face_landmarks.dat` is required and is intentionally kept in the repository because the app depends on it at runtime.
- Local caches, bytecode, and virtual environment files are ignored through `.gitignore`.
