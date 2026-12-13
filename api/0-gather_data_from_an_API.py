#!/usr/bin/python3
import requests
import sys

if __name__ == "__main__":
    employee_id = int(sys.argv[1])

    user_url = "https://jsonplaceholder.typicode.com/users/{}".format(
        employee_id
    )
    todos_url = "https://jsonplaceholder.typicode.com/todos"

    user = requests.get(user_url).json()
    todos = requests.get(
        todos_url, params={"userId": employee_id}
    ).json()

    employee_name = user.get("name")
    completed_tasks = [task for task in todos if task.get("completed")]
    total_tasks = len(todos)

    print(
        "Employee {} is done with tasks({}/{}):".format(
            employee_name, len(completed_tasks), total_tasks
        )
    )

    for task in completed_tasks:
        print("\t {}".format(task.get("title")))

