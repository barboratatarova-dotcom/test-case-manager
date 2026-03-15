import csv
from testcase import TestCase


class TestManager:

    def __init__(self, file):
        self.file = file

    def add_test(self, test):

        with open(self.file, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(test.to_list())

    def show_tests(self):

        try:
            with open(self.file, "r") as f:
                reader = csv.reader(f)

                for row in reader:
                    test = TestCase(row[0], row[1], row[2])
                    test.show()

        except:
            print("No tests found")

    def search_by_priority(self, priority):

        with open(self.file, "r") as f:
            reader = csv.reader(f)

            for row in reader:
                if row[1].lower() == priority.lower():
                    test = TestCase(row[0], row[1], row[2])
                    test.show()