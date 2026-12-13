import unittest


class CiProbe(unittest.TestCase):
    def test_fails_on_purpose(self) -> None:
        self.fail("CI probe: this PR must be blocked")
