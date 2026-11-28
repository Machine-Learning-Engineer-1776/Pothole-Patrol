"""Resolve demo files from this repo so the app does not depend on the cwd.

## The model and the driving clip are already in the repo. The still photos
## named in the UI are not. Each helper returns an existing path or None.
"""

import os

APP_DIR = os.path.dirname(os.path.abspath(__file__))

## Search order for the ONNX weights: the working directory first (the old
## "copy the file here" habit), then next to the app, then Model/.
MODEL_CANDIDATES = (
    os.path.abspath("pothole-model.onnx"),
    os.path.join(APP_DIR, "pothole-model.onnx"),
    os.path.join(APP_DIR, "Model", "pothole-model.onnx"),
)

## The committed clip is Demo Video/pothole_demo.mp4. The old path is kept
## as a fallback in case someone later adds a re-encoded file there.
VIDEO_CANDIDATES = (
    os.path.join(APP_DIR, "Demo Video", "pothole_demo.mp4"),
    os.path.join(APP_DIR, "Demo-Videos", "pothole_demo_h264.mp4"),
    os.path.abspath(os.path.join("Demo Video", "pothole_demo.mp4")),
    os.path.abspath(os.path.join("Demo-Videos", "pothole_demo_h264.mp4")),
)

## The UI still lists pothole1.jpg through pothole5.jpg. That folder is not
## in this repo, so the app must treat a missing folder as a warning, not a crash.
EXAMPLE_DIR_CANDIDATES = (
    os.path.join(APP_DIR, "Example Photos"),
    os.path.abspath("Example Photos"),
)

EXAMPLE_FILENAMES = {
    "Pothole 1": "pothole1.jpg",
    "Pothole 2": "pothole2.jpg",
    "Pothole 3": "pothole3.jpg",
    "Pothole 4": "pothole4.jpg",
    "Pothole 5": "pothole5.jpg",
}


def first_existing(paths):
    for path in paths:
        if os.path.isfile(path):
            return path
    return None


def find_model_path():
    return first_existing(MODEL_CANDIDATES)


def find_video_path():
    return first_existing(VIDEO_CANDIDATES)


def find_example_dir():
    for path in EXAMPLE_DIR_CANDIDATES:
        if os.path.isdir(path):
            return path
    return None
