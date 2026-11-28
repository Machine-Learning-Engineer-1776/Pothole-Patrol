"""Checks that demo paths point at files that exist, and missing stills are handled."""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

from demo_paths import (  # noqa: E402
    EXAMPLE_FILENAMES,
    find_example_dir,
    find_model_path,
    find_video_path,
)


class DemoPathTests(unittest.TestCase):
    def test_model_is_in_model_folder(self):
        path = find_model_path()
        self.assertIsNotNone(path)
        self.assertTrue(path.endswith(os.path.join("Model", "pothole-model.onnx")))
        self.assertTrue(os.path.isfile(path))

    def test_video_is_the_committed_clip(self):
        path = find_video_path()
        self.assertIsNotNone(path)
        self.assertTrue(path.endswith(os.path.join("Demo Video", "pothole_demo.mp4")))
        self.assertTrue(os.path.isfile(path))

    def test_example_photos_are_not_in_the_repo(self):
        ## No stills were found in this repo, so the helper must return None
        ## rather than pointing at a made-up folder.
        self.assertIsNone(find_example_dir())
        self.assertFalse(os.path.isdir(os.path.join(ROOT, "Example Photos")))
        for name in EXAMPLE_FILENAMES.values():
            self.assertFalse(os.path.isfile(os.path.join(ROOT, "Example Photos", name)))


class OnnxSmokeTests(unittest.TestCase):
    def test_model_runs_on_a_blank_image(self):
        ## Confirms onnxruntime 1.23.2 (Python 3.10, matches the live server)
        ## can load this file (ONNX opset 22) and return the YOLOv8 output
        ## shape the postprocess code expects.
        import numpy as np
        import onnxruntime as ort

        session = ort.InferenceSession(
            find_model_path(), providers=["CPUExecutionProvider"]
        )
        blank = np.zeros((1, 3, 640, 640), dtype=np.float32)
        outputs = session.run(None, {"images": blank})
        self.assertEqual(len(outputs), 1)
        self.assertEqual(tuple(outputs[0].shape), (1, 5, 8400))


if __name__ == "__main__":
    unittest.main()
