"""Tests for the default OpenMausBot checkout path in pilot.py (ZAB-176).

The default must follow the home directory of whoever runs the pilot, never a hard-coded machine path,
and the ZS_PILOT_OMB_DIR override must still win.

Run: python3 -m unittest discover -s 02-stack/openmausbot/tests   (standard library only, no network, no subprocess)
"""
from __future__ import annotations

import importlib
import os
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))

import pilot  # noqa: E402

ENV_KEY = "ZS_PILOT_OMB_DIR"


class OmbDirPathTests(unittest.TestCase):
    def setUp(self) -> None:
        self._saved = os.environ.get(ENV_KEY)

    def tearDown(self) -> None:
        if self._saved is None:
            os.environ.pop(ENV_KEY, None)
        else:
            os.environ[ENV_KEY] = self._saved
        importlib.reload(pilot)

    def test_omb_dir_default_is_under_home(self) -> None:
        os.environ.pop(ENV_KEY, None)
        importlib.reload(pilot)
        self.assertEqual(pilot.OMB_DIR, Path.home() / "projects/tools/third-party/OpenMausBot")

    def test_omb_dir_env_override_wins(self) -> None:
        os.environ[ENV_KEY] = "/tmp/zs-pilot-omb-override"
        importlib.reload(pilot)
        self.assertEqual(pilot.OMB_DIR, Path("/tmp/zs-pilot-omb-override"))


if __name__ == "__main__":
    unittest.main()
