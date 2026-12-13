#!/usr/bin/python3
"""Export the TODO lists of all employees to a JSON file."""
import collections
import json
import requests

API_URL = "https://jsonplaceholder.typicode.com"


def main():
    """Write the tasks of every employee to todo_all_employees.json."""
    users = requests.get("{}/users".format(API_URL)).json()
    todos = requests.get("{}/todos".format(API_URL)).json()
    all_tasks = collections.OrderedDict()

    for user in users:
        all_tasks[str(user.get("id"))] = [collections.OrderedDict([
            ("username", user.get("username")),
            ("task", task.get("title")),
            ("completed", task.get("completed"))])
            for task in todos if task.get("userId") == user.get("id")]

    with open("todo_all_employees.json", "w") as json_file:
        json.dump(all_tasks, json_file)


if __name__ == "__main__":
    main()
