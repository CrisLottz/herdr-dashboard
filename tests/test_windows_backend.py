"""GPU usage on Windows, from made-up counter samples."""

import sys
import unittest


@unittest.skipUnless(sys.platform == "win32", "Windows only")
class BusiestEngine(unittest.TestCase):
    def usage(self, *samples):
        from hdash.system.windows import busiest_engine
        return busiest_engine({
            f"pid_{pid}_luid_0x00000000_0x0000{gpu}_phys_0_eng_{eng}_engtype_{kind}": percent
            for pid, gpu, eng, kind, percent in samples})

    def test_compute_load_counts(self):
        self.assertEqual(self.usage((10, "aaaa", 0, "3D", 1.0), (20, "aaaa", 2, "Compute 0", 93.0)), 93.0)

    def test_processes_on_one_engine_add_up(self):
        self.assertEqual(self.usage((10, "aaaa", 0, "3D", 30.0), (20, "aaaa", 0, "3D", 25.0)), 55.0)

    def test_different_engines_do_not_add_up(self):
        # Two engines of the same type, and the same engine number on two GPUs.
        self.assertEqual(self.usage((10, "aaaa", 1, "Copy", 60.0), (10, "aaaa", 4, "Copy", 50.0),
                                    (10, "bbbb", 1, "Copy", 40.0)), 60.0)

    def test_limits(self):
        self.assertEqual(self.usage(), 0.0)
        self.assertEqual(self.usage((10, "aaaa", 0, "3D", 70.0), (20, "aaaa", 0, "3D", 40.0)), 100.0)


if __name__ == "__main__":
    unittest.main()
