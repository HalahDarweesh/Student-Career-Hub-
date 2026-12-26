"""
Student Career Hub - Internship & Job Application Tracker
Phase 3 - Team 5

Uses: strings, lists, tuples and dictionaries.
Data is saved to a plain text file (career_data.txt) and read back with split().
"""

DATA_FILE = "career_data.txt"

# ---------------------------------------------------------------
# DATA
# ---------------------------------------------------------------
statuses = ("Interested", "Applied", "Under Review",
            "Interview", "Accepted", "Rejected")      # tuple (fixed values)
opp_types = ("Internship", "Job")                     # tuple (fixed values)

# opportunity id -> (company, position, type, location, skills list, deadline)
opportunities = {}
# opportunity id -> status (a string from the statuses tuple)
applications = {}
# list of the student's skills
student_skills = []


# ---------------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------------
def get_choice(prompt, low, high):
    """Ask for a number between low and high. Repeat until valid."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and low <= int(text) <= high:
            return int(text)
        print("Invalid choice")


def get_text(prompt):
    """Ask for text that is not empty."""
    while True:
        text = input(prompt).strip()
        text = text.replace("|", "-")      # "|" is used as the separator in the file
        if text != "":
            return text
        print("This field cannot be empty.")


def make_skill_list(text):
    """Turn 'Python, SQL , git' into ['python', 'sql', 'git'] (no duplicates)."""
    skills = []
    for piece in text.split(","):
        skill = piece.strip().lower()
        if skill != "" and skill not in skills:
            skills.append(skill)
    return skills


def is_valid_date(text):
    """Check that text looks like YYYY-MM-DD with a real month and day."""
    if len(text) != 10 or text[4] != "-" or text[7] != "-":
        return False
    year = text[0:4]
    month = text[5:7]
    day = text[8:10]
    if not (year.isdigit() and month.isdigit() and day.isdigit()):
        return False
    if int(month) < 1 or int(month) > 12:
        return False
    if int(day) < 1 or int(day) > 31:
        return False
    return True


def get_date(prompt):
    """Ask for a valid date. Repeat until valid."""
    while True:
        text = input(prompt).strip()
        if is_valid_date(text):
            return text
        print("Invalid date. Use the format YYYY-MM-DD (example: 2026-12-31).")


def next_id():
    """Return the next free opportunity id."""
    if len(opportunities) == 0:
        return 1
    return max(opportunities) + 1


def show_opportunity(opp_id):
    """Print one opportunity as a line of text."""
    company, position, opp_type, location, skills, deadline = opportunities[opp_id]
    mark = ""
    if opp_id in applications:
        mark = "  [saved]"
    print(f"{opp_id}. {company} - {position} ({opp_type}, {location}) "
          f"| deadline: {deadline}{mark}")
    print("     skills: " + ", ".join(skills))


# ---------------------------------------------------------------
# FEATURES
# ---------------------------------------------------------------
def add_opportunity():
    print("\n--- Add Opportunity ---")
    company = get_text("Company: ")
    position = get_text("Position: ")
    print("Type: 1) Internship  2) Job")
    kind = get_choice("Choose type: ", 1, 2)
    location = get_text("Location: ")
    skills = []
    while len(skills) == 0:
        skills = make_skill_list(get_text("Required skills (comma-separated): "))
    deadline = get_date("Deadline (YYYY-MM-DD): ")

    new_id = next_id()
    opportunities[new_id] = (company, position, opp_types[kind - 1],
                             location, skills, deadline)
    print(f"Added '{position}' at {company} (ID {new_id}).")


def display_opportunities():
    print("\n--- All Opportunities ---")
    if len(opportunities) == 0:
        print("No opportunities yet.")
        return
    for opp_id in sorted(opportunities):
        show_opportunity(opp_id)


def search_opportunities():
    print("\n--- Search ---")
    print("Search by: 1) Company  2) Position  3) Skill")
    field = get_choice("Choose: ", 1, 3)
    keyword = get_text("Keyword: ").lower()

    results = []                       # list of matching ids
    for opp_id in sorted(opportunities):
        company, position, opp_type, location, skills, deadline = opportunities[opp_id]
        if field == 1 and keyword in company.lower():
            results.append(opp_id)
        elif field == 2 and keyword in position.lower():
            results.append(opp_id)
        elif field == 3:
            for skill in skills:
                if keyword in skill:
                    results.append(opp_id)
                    break

    if len(results) == 0:
        print("No matching opportunities found.")
    else:
        print(f"Found {len(results)} result(s):")
        for opp_id in results:
            show_opportunity(opp_id)


def ask_opportunity_id():
    """Ask for an existing opportunity id. Returns 0 if the user cancels."""
    while True:
        text = input("Enter opportunity ID (0 to cancel): ").strip()
        if text == "0":
            return 0
        if text.isdigit() and int(text) in opportunities:
            return int(text)
        print("No opportunity with that ID.")


def save_as_application():
    print("\n--- Save as Application ---")
    display_opportunities()
    if len(opportunities) == 0:
        return
    opp_id = ask_opportunity_id()
    if opp_id == 0:
        return
    if opp_id in applications:
        print("Already in applications")
        return
    applications[opp_id] = statuses[0]          # starts as "Interested"
    print("Saved with status 'Interested'.")


def show_applications():
    print("\n--- My Applications ---")
    if len(applications) == 0:
        print("You have no applications yet.")
        return
    for opp_id in sorted(applications):
        company = opportunities[opp_id][0]
        position = opportunities[opp_id][1]
        print(f"{opp_id}. {company} - {position}: {applications[opp_id]}")


def update_status():
    print("\n--- Update Status ---")
    if len(applications) == 0:
        print("You have no applications yet.")
        return
    show_applications()
    while True:
        text = input("Enter application ID (0 to cancel): ").strip()
        if text == "0":
            return
        if text.isdigit() and int(text) in applications:
            opp_id = int(text)
            break
        print("No application with that ID.")

    for number in range(len(statuses)):
        print(f"  {number + 1}. {statuses[number]}")
    choice = get_choice("New status number: ", 1, len(statuses))
    applications[opp_id] = statuses[choice - 1]
    print("Status updated to '" + statuses[choice - 1] + "'.")


def enter_skills():
    print("\n--- My Skills ---")
    if len(student_skills) > 0:
        print("Current skills: " + ", ".join(student_skills))
    new_skills = make_skill_list(get_text("Skills to add (comma-separated): "))
    for skill in new_skills:
        if skill not in student_skills:
            student_skills.append(skill)
    print("Your skills: " + ", ".join(student_skills))


def match_skills():
    print("\n--- Skills Matching ---")
    if len(student_skills) == 0:
        print("Enter your skills first (menu option 7).")
        return
    if len(opportunities) == 0:
        print("No opportunities to compare with.")
        return
    display_opportunities()
    opp_id = ask_opportunity_id()
    if opp_id == 0:
        return

    required = opportunities[opp_id][4]
    matching = []
    missing = []
    for skill in required:
        if skill in student_skills:
            matching.append(skill)
        else:
            missing.append(skill)

    percentage = len(matching) / len(required) * 100
    print("Matching skills: " + (", ".join(matching) if matching else "none"))
    print("Missing skills : " + (", ".join(missing) if missing else "none"))
    print(f"Match: {percentage:.0f}%")


# ---------------------------------------------------------------
# SAVING AND LOADING (plain text file)
# One line per record, fields separated by "|":
#   OPP|id|company|position|type|location|skill1,skill2|deadline
#   APP|id|status
#   SKILL|skill
# ---------------------------------------------------------------
def save_data():
    lines = []
    for opp_id in sorted(opportunities):
        company, position, opp_type, location, skills, deadline = opportunities[opp_id]
        lines.append("OPP|" + str(opp_id) + "|" + company + "|" + position + "|"
                     + opp_type + "|" + location + "|" + ",".join(skills)
                     + "|" + deadline)
    for opp_id in sorted(applications):
        lines.append("APP|" + str(opp_id) + "|" + applications[opp_id])
    for skill in student_skills:
        lines.append("SKILL|" + skill)

    file = open(DATA_FILE, "w")
    for line in lines:
        file.write(line + "\n")
    file.close()
    print("Data saved to " + DATA_FILE)


def load_data():
    """Read the data file. Returns True if any data was loaded."""
    open(DATA_FILE, "a").close()          # creates the file if it does not exist
    file = open(DATA_FILE, "r")
    lines = file.readlines()
    file.close()

    for line in lines:
        line = line.strip()
        if line == "":
            continue
        parts = line.split("|")
        if parts[0] == "OPP" and len(parts) == 8 and parts[1].isdigit():
            opportunities[int(parts[1])] = (parts[2], parts[3], parts[4],
                                            parts[5], parts[6].split(","), parts[7])
        elif parts[0] == "APP" and len(parts) == 3 and parts[1].isdigit():
            if parts[2] in statuses:
                applications[int(parts[1])] = parts[2]
        elif parts[0] == "SKILL" and len(parts) == 2:
            student_skills.append(parts[1])
    return len(opportunities) > 0


# ---------------------------------------------------------------
# SAMPLE DATA AND MAIN MENU
# ---------------------------------------------------------------
def load_sample_data():
    opportunities[1] = ("TechNova", "Software Engineering Intern", "Internship",
                        "Amman", ["python", "git", "sql"], "2026-12-20")
    opportunities[2] = ("DataBridge", "Data Analyst Intern", "Internship",
                        "Remote", ["python", "sql", "excel", "statistics"], "2026-12-05")
    opportunities[3] = ("PixelWorks", "Junior Web Developer", "Job",
                        "Amman", ["html", "css", "javascript"], "2027-01-15")


def show_menu():
    print("\n" + "=" * 44)
    print("        STUDENT CAREER HUB (Phase 3)")
    print("=" * 44)
    print("1. Add opportunity")
    print("2. Display opportunities")
    print("3. Search opportunities")
    print("4. Save opportunity as application")
    print("5. Show my applications")
    print("6. Update application status")
    print("7. Enter my skills")
    print("8. Match my skills with an opportunity")
    print("9. Save data now")
    print("0. Exit")


def main():
    if not load_data():            # no saved data yet -> start with samples
        load_sample_data()
    while True:
        show_menu()
        choice = get_choice("Choose an option: ", 0, 9)
        if choice == 0:
            save_data()
            print("Goodbye!")
            break
        elif choice == 1:
            add_opportunity()
        elif choice == 2:
            display_opportunities()
        elif choice == 3:
            search_opportunities()
        elif choice == 4:
            save_as_application()
        elif choice == 5:
            show_applications()
        elif choice == 6:
            update_status()
        elif choice == 7:
            enter_skills()
        elif choice == 8:
            match_skills()
        elif choice == 9:
            save_data()


main()


# ---- Test cases ----
# 1. Add opportunity "Software Intern" at "TechNova" -> stored in opportunities (new ID, shown in the list)
# 2. Search by company "tech"                        -> finds TechNova (not case-sensitive)
# 3. Save the same opportunity as application twice  -> message "Already in applications"
# 4. Enter "abc" as menu choice                      -> message "Invalid choice"
# 5. Enter "31/12/2026" as a deadline                -> message "Invalid date. Use the format YYYY-MM-DD ..."
