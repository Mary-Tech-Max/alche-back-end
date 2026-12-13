#!/usr/bin/python3
"""Export the TODO list of a given employee to a JSON file."""
import collections
import json
import requests
import sys

API_URL = "https://jsonplaceholder.typicode.com"


def main(employee_id):
    """Write all tasks of the employee to <employee_id>.json."""
    user = requests.get("{}/users/{}".format(API_URL, employee_id)).json()
    todos = requests.get("{}/todos".format(API_URL),
                         params={"userId": employee_id}).json()
    tasks = [collections.OrderedDict([
        ("task", task.get("title")),
        ("completed", task.get("completed")),
        ("username", user.get("username"))]) for task in todos]

    with open("{}.json".format(employee_id), "w") as json_file:
        json.dump({str(employee_id): tasks}, json_file)


if __name__ == "__main__":
    main(int(sys.argv[1]))
