import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("repair_jobs.json")


def load_repair_jobs():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return []


def save_repair_jobs(repair_jobs):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(repair_jobs, file, indent=4)


def add_repair_job(repair_jobs):
    customer = input("Enter customer name: ").strip()

    if not customer:
        print("Customer name cannot be empty.")
        return

    device = input("Enter device name: ").strip()

    if not device:
        print("Device name cannot be empty.")
        return

    issue = input("Describe the repair issue: ").strip()

    if not issue:
        print("Repair issue cannot be empty.")
        return

    job = {
        "id": max((job["id"] for job in repair_jobs), default=0) + 1,
        "customer": customer,
        "device": device,
        "issue": issue,
        "status": "Pending"
    }

    repair_jobs.append(job)
    save_repair_jobs(repair_jobs)
    print("Repair job added successfully!")

def view_repair_jobs(repair_jobs):
    if not repair_jobs:
        print("No repair jobs found.")
        return

    print("\n--- Repair Jobs ---")

    for job in repair_jobs:
        print(f"\nJob ID: {job['id']}")
        print(f"Customer: {job['customer']}")
        print(f"Device: {job['device']}")
        print(f"Issue: {job['issue']}")
        print(f"Status: {job['status']}")


def search_repair_jobs(repair_jobs):
    keyword = input("Enter customer or device name: ").strip().lower()

    if not keyword:
        print("Please enter a search term.")
        return

    results = []

    for job in repair_jobs:
        if keyword in job["customer"].lower() or keyword in job["device"].lower():
            results.append(job)

    if results:
        print("Matching repair jobs found!")
        view_repair_jobs(results)
    else:
        print("No matching repair jobs found.")


def update_repair_status(repair_jobs):
    if not repair_jobs:
        print("No repair jobs found.")
        return

    view_repair_jobs(repair_jobs)
    job_id = input("Enter job ID: ").strip()

    for job in repair_jobs:
        if str(job["id"]) == job_id:
            print("1. Pending")
            print("2. In Progress")
            print("3. Completed")

            choice = input("Choose new status: ").strip()

            statuses = {
                "1": "Pending",
                "2": "In Progress",
                "3": "Completed"
            }

            if choice in statuses:
                job["status"] = statuses[choice]
                save_repair_jobs(repair_jobs)
                print("Repair status updated successfully!")
            else:
                print("Invalid status choice.")

            return

    print("Repair job not found.")

def repair_summary(repair_jobs):
    print("\n--- Repair Job Summary ---")

    print(f"Total repair jobs: {len(repair_jobs)}")

    status_counts = {}

    for job in repair_jobs:
        status = job["status"]
        status_counts[status] = status_counts.get(status, 0) + 1

    for status, count in status_counts.items():
        print(f"{status}: {count}")

def main():
    repair_jobs = load_repair_jobs()

    print("Welcome to FixTrack!")

    while True:
        print("\n1. Add repair job")
        print("2. View repair jobs")
        print("3. Search repair jobs")
        print("4. Update repair status")
        print("5. Repair job summary")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_repair_job(repair_jobs)
        elif choice == "2":
            view_repair_jobs(repair_jobs)
        elif choice == "3":
            search_repair_jobs(repair_jobs)
        elif choice == "4":
            update_repair_status(repair_jobs)
        elif choice == "5":
            repair_summary(repair_jobs)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()