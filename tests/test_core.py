import unittest
import core

class TestTool(unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(core.is_looping(['read:a', 'read:a', 'read:a']))

if __name__ == "__main__":
    unittest.main()
