from tabulate import tabulate


headers = ["ID", "Name", "Role"]
rows = [
    [1, "Alice", "Developer"],
    [2, "Bob", "Designer"],
    [3, "Charlie", "Manager"],
]


print(tabulate(rows, headers=headers, tablefmt="grid"))