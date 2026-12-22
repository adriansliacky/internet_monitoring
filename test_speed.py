import os
import tempfile
import unittest


class SpeedTest(unittest.TestCase):
    def test_loads_the_bundled_library(self):
        # speed.py was called speedtest.py, so it imported itself instead of the library.
        old = os.getcwd()
        with tempfile.TemporaryDirectory() as folder:
            os.chdir(folder)  # importing speed.py creates its CSV here
            try:
                import speed
            finally:
                os.chdir(old)
        self.assertTrue(hasattr(speed.speedtest, "Speedtest"))


if __name__ == "__main__":
    unittest.main()
