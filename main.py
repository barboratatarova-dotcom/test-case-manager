from testcase import TestCase
from manager import TestManager
from api import API

manager = TestManager("testcases.csv")
api = API()

while True:

    print("\nTest Case Manager")
    print("1 - Add test case")
    print("2 - Show all tests")
    print("3 - Search by area")
    print("4 - Show tasks from API")
    print("5 - Exit")

    choice = input("Choose option: ")

    if choice == "1":

        name = input("Test name: ")
        priority = input("Area (TVM/OV41/SV51): ")
        status = input("Status (Pass/Fail/Not tested): ")

        test = TestCase(name, priority, status)

        manager.add_test(test)

        print("Test case added")

    elif choice == "2":

        manager.show_tests()

    elif choice == "3":

        p = input("Area: ")

        manager.search_by_priority(p)

    elif choice == "4":

        api.get_example_bugs()

    elif choice == "5":

        break