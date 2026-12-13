#!/usr/bin/python3
"""Display the TODO list progress of a given employee."""
import requests
import sys

API_URL = "https://jsonplaceholder.typicode.com"


def main(employee_id):
    """Print the completed tasks of the employee matching employee_id."""
    user = requests.get("{}/users/{}".format(API_URL, employee_id)).json()
    todos = requests.get("{}/todos".format(API_URL),
                         params={"userId": employee_id}).json()
    done = [task for task in todos if task.get("completed")]

    print("Employee {} is done with tasks({}/{}):".format(
        user.get("name"), len(done), len(todos)))
    for task in done:
        print("\t {}".format(task.get("title")))


if __name__ == "__main__":
    main(int(sys.argv[1]))
