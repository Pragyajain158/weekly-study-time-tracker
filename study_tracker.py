
import json
import os
import matplotlib.pyplot as plt

FILE_NAME = "study_sessions.json"

days = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}


sample_sessions = [
    {"day": 1, "subject": "Programming for Problem Solving using Python", "minutes": 60},
    {"day": 1, "subject": "Engineering Physics", "minutes": 45},
    {"day": 2, "subject": "Web Development I", "minutes": 50},
    {"day": 2, "subject": "Design Thinking & Prototyping", "minutes": 40},
    {"day": 3, "subject": "CS Fundamentals & Career Pathways", "minutes": 60},
    {"day": 3, "subject": "Probability, Statistics & Linear Algebra", "minutes": 35},
    {"day": 4, "subject": "Programming for Problem Solving using Python", "minutes": 75},
    {"day": 4, "subject": "Engineering Physics", "minutes": 30},
    {"day": 5, "subject": "Web Development I", "minutes": 60},
    {"day": 5, "subject": "Design Thinking & Prototyping", "minutes": 45}
]



def save_sessions(sessions):
    with open(FILE_NAME, "w") as file:
        json.dump(sessions, file, indent=4)


def load_sessions():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read saved data. Loading sample sessions.")
    save_sessions(sample_sessions)
    return sample_sessions.copy()


def add_session(sessions):
    print("\n--- Add Study Session ---")

    try:
        day = int(input("Enter day (1=Monday to 7=Sunday): "))

        if day not in days:
            print("Invalid day. Enter a number from 1 to 7.")
            return

        subject = input("Enter subject: ").strip()

        if not subject:
            print("Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied: "))

        if minutes <= 0:
            print("Minutes must be a positive whole number.")
            return

        sessions.append({
            "day": day,
            "subject": subject,
            "minutes": minutes
        })

        save_sessions(sessions)
        print("Study session added successfully!")

    except ValueError:
        print("Invalid input. Please enter numbers where required.")


def view_sessions(sessions):
    print("\n--- Saved Study Sessions ---")

    if not sessions:
        print("No saved sessions found.")
        return

    for i, session in enumerate(sessions, start=1):
        print(
            f"{i}. {days[session['day']]} | "
            f"{session['subject']} | "
            f"{session['minutes']} minutes"
        )


def show_summary(sessions):
    print("\n--- Weekly Study Summary ---")

    if not sessions:
        print("No study sessions available.")
        return

    total = sum(session["minutes"] for session in sessions)

    print("Total study time:", total, "minutes")
    print("Total study hours:", format(total / 60, ".2f"))

    subject_totals = {}

    for session in sessions:
        subject = session["subject"]
        subject_totals[subject] = (
            subject_totals.get(subject, 0) + session["minutes"]
        )

    print("\nSubject-wise study time:")

    for subject, minutes in subject_totals.items():
        print(subject, ":", minutes, "minutes")


def display_charts(sessions):
    print("\n--- Study Time Charts ---")

    if not sessions:
        print("No data available for charts.")
        return

    subject_totals = {}

    for session in sessions:
        subject = session["subject"]
        subject_totals[subject] = (
            subject_totals.get(subject, 0) + session["minutes"]
        )

    daily_totals = {day: 0 for day in days.values()}

    for session in sessions:
        day_name = days[session["day"]]
        daily_totals[day_name] += session["minutes"]

    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.bar(subject_totals.keys(), subject_totals.values())
    plt.title("Study Time by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Minutes Studied")
    plt.xticks(rotation=20)

    plt.subplot(1, 2, 2)
    plt.bar(daily_totals.keys(), daily_totals.values())
    plt.title("Study Time by Day")
    plt.xlabel("Day")
    plt.ylabel("Minutes Studied")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("study_time_charts.png")
    print("Chart saved as study_time_charts.png")

    plt.show()


def main():
    sessions = load_sessions()

    print("Welcome to Weekly Study Time Tracker!")
    print("10 sample study sessions loaded.")

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Add a Study Session")
        print("2. View Saved Sessions")
        print("3. Show Weekly Summary")
        print("4. Display Charts")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_session(sessions)

        elif choice == "2":
            view_sessions(sessions)

        elif choice == "3":
            show_summary(sessions)

        elif choice == "4":
            display_charts(sessions)

        elif choice == "5":
            print("Thank you for using Weekly Study Time Tracker!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
