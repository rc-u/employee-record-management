import json
import os

FILE = "employees.json"


def load():
    if not os.path.exists(FILE):
        return {}
    with open(FILE) as f:
        return json.load(f)


def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)


def add(data):
    eid = input("Employee ID: ").strip()
    if eid in data:
        print("ID already exists")
        return
    name = input("Name: ").strip()
    dept = input("Department: ").strip()
    salary = float(input("Salary: "))
    data[eid] = {"name": name, "dept": dept, "salary": salary}
    save(data)
    print("Employee added")


def search(data):
    key = input("Enter ID or name: ").strip().lower()
    found = False
    for eid, e in data.items():
        if key == eid.lower() or key in e["name"].lower():
            show(eid, e)
            found = True
    if not found:
        print("No match found")


def update(data):
    eid = input("Employee ID: ").strip()
    if eid not in data:
        print("Employee not found")
        return
    data[eid]["salary"] = float(input("New salary: "))
    save(data)
    print("Salary updated")


def show(eid, e):
    print(f"{eid:<8}{e['name']:<20}{e['dept']:<15}{e['salary']:>10.2f}")


def display(data):
    if not data:
        print("No records")
        return
    print(f"{'ID':<8}{'Name':<20}{'Dept':<15}{'Salary':>10}")
    for eid, e in data.items():
        show(eid, e)


def main():
    data = load()
    menu = {"1": add, "2": search, "3": update, "4": display}
    while True:
        print("\n1. Add  2. Search  3. Update salary  4. Display  5. Exit")
        choice = input("Choice: ").strip()
        if choice == "5":
            break
        action = menu.get(choice)
        if action:
            action(data)
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
