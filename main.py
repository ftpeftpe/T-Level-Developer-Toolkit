# This Python Program contains 5 resources, each a dictionary.
# The resources are stored inside a list, each row in the list contains: Title, Subject, Difficulty

# A function displays all the resources
# A function will display the resources for a chosen subject.

resources = []

resources_1 = {
    "title":  "Introduction to Python",
    "subject": "Computer Science",
    "Difficulty": "Easy"

}

resources.append(resources_1)

resources_2 = {
    "title": "Basic Algorithms",
    "subject": "Computer Science",
    "Difficulty": "Beginner"

}

resources.append(resources_2)

resources_3 = {
    "title": "Search & Sorting",
    "subject": "Computer Science",
    "Difficulty": "Medium"

}

resources.append(resources_3)

resources_4 = {
    "title": "Lists, Tuples, and Dictionaries",
    "subject": "Computer Science",
    "Difficulty": "Advanced"

}

resources.append(resources_4)

resources_5 = {
    "title": "If, else, elif",
    "subject": "Computer Science",
    "Difficulty": "Beginner"

}

resources.append(resources_5)

def resource_displayer():

    # Displays the available resources. e.g. Computer Science

    print(len(resources))
    print(resources)

def resource_picker(resources):

    #  allows the user to pick one before displaying.

    subject_list = set(item["subject"] for item in resources)
    print("Available Subjects:", ", ".join(subject_list))


    resource_choice = input("Please choose a resource: ").strip()

    matches = [item for item in resources if item["subject"].lower() == resource_choice.lower()]

    if matches:
        for item in matches:
            print(f" - {item['title']} ({item['Difficulty']})")
    else:
        print("No matches")
resource_picker(resources)
