#!/usr/bin/python3
"""Export the TODO list of a given employee to a CSV file."""
import csv
import requests
import sys

API_URL = "https://jsonplaceholder.typicode.com"


def main(employee_id):
    """Write all tasks of the employee to <employee_id>.csv."""
    user = requests.get("{}/users/{}".format(API_URL, employee_id)).json()
    todos = requests.get("{}/todos".format(API_URL),
                         params={"userId": employee_id}).json()

    with open("{}.csv".format(employee_id), "w", newline="") as csv_file:
        writer = csv.writer(csv_file, quoting=csv.QUOTE_ALL,
                            lineterminator="\n")
        for task in todos:
            writer.writerow([employee_id, user.get("username"),
                             task.get("completed"), task.get("title")])


if __name__ == "__main__":
    main(int(sys.argv[1]))
