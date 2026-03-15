import requests


class API:

    def get_example_bugs(self):

        url = "https://jsonplaceholder.typicode.com/todos"

        response = requests.get(url)
        data = response.json()

        print("\nExample tasks from API:")

        for item in data[:5]:
            print(item["title"])