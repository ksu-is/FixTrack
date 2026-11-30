def add_repair_job(repair_jobs):
    customer = input("Enter customer name: ")
    device = input("Enter device name: ")
    issue = input("Describe the repair issue: ")

    job = {
        "id": len(repair_jobs) + 1,
        "customer": customer,
        "device": device,
        "issue": issue,
        "status": "Pending"
    }

    repair_jobs.append(job)
    print("Repair job added successfully!")


def main():
    repair_jobs = []

    print("Welcome to FixTrack!")

    while True:
        print("\n1. Add repair job")
        print("2. View repair jobs")
        print("3. Search repair jobs")
        print("4. Update repair status")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_repair_job(repair_jobs)
        elif choice == "5":
            print("Goodbye!")
            break
        elif choice in ("2", "3", "4"):
            print("This option is coming soon.")
        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
