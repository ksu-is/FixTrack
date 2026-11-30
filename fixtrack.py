def main():
    print("Welcome to FixTrack!")

    while True:
        print("\n1. Add repair job")
        print("2. View repair jobs")
        print("3. Search repair jobs")
        print("4. Update repair status")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "5":
            print("Goodbye!")
            break
        elif choice in ("1", "2", "3", "4"):
            print("This option is coming soon.")
        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()