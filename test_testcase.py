import test_testcase
from testcase import TestCase


class TestTestCase(unittest.TestCase):

    def test_creation(self):

        test = TestCase("Login test", "High", "Pass")

        self.assertEqual(test.name, "Login test")
        self.assertEqual(test.priority, "High")
        self.assertEqual(test.status, "Pass")


if __name__ == "__main__":
    unittest.main()
