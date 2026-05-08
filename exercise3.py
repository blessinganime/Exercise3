
import requests
import json
import os

"""
INSTRUCTIONS:
Complete the following 5 tasks. Each task builds on the concepts 
of context managers (with statement), JSON parsing, and API communication.
"""

def task_1_append_logger():
    """
    TASK 1: The Persistent Logger
    Goal: Use the 'append' mode to add timestamps to a file.
    Instructions:
    1. Open a file named 'session_log.txt' in append mode ('a').
    2. Prompt the user for a short note.
    3. Write that note to the file on a new line.
    4. Read the entire file and print it to show the history.
    """
    print("--- Task 1: Append Logger ---")
    
    note = input("Enter a note for the log: ")

    # Append note to file
    with open("session_log.txt", "a") as file:
        file.write(note + "\n")

    # Read and display file contents
    print("\nSession Log History:")
    with open("session_log.txt", "r") as file:
        print(file.read())


def task_2_word_count_utility():
    """
    TASK 2: The File Analyzer
    Goal: Read a file and perform basic data analysis.
    Instructions:
    1. Create a file 'lehman_motto.txt' with the text: 
       "Knowledge is Power. Go Lightning! Python makes data easy."
    2. Read the file and count how many words are in it.
    3. Print the word count.
    """
    print("\n--- Task 2: Word Count Utility ---")

    text = "Knowledge is Power. Go Lightning! Python makes data easy."

    # Write text to file
    with open("lehman_motto.txt", "w") as file:
        file.write(text)

    # Read file and count words
    with open("lehman_motto.txt", "r") as file:
        content = file.read()
        words = content.split()
        print("Word Count:", len(words))


def task_3_api_status_checker():
    """
    TASK 3: API Resilience
    Goal: Handle different HTTP status codes.
    Instructions:
    1. Attempt to fetch data from: https://jsonplaceholder.typicode.com/posts/101
    2. (Note: This ID might not exist or return a specific status).
    3. If status is 200, print the data.
    4. If status is 404, print "Error: Post not found."
    5. Use a try-except block to catch network timeout errors.
    """
    print("\n--- Task 3: API Status Checker ---")

    url = "https://jsonplaceholder.typicode.com/posts/101"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()
            print("Post Data:")
            print(json.dumps(data, indent=4))

        elif response.status_code == 404:
            print("Error: Post not found.")

        else:
            print(f"Unexpected Status Code: {response.status_code}")

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")

    except requests.exceptions.RequestException as e:
        print("Network Error:", e)


def task_4_data_filtering():
    """
    TASK 4: JSON Data Processing
    Goal: Filter specific info from a JSON response.
    Instructions:
    1. Fetch a list of users from: https://jsonplaceholder.typicode.com/users
    2. Loop through the users and print only the names of users 
       who live in a suite (check if 'suite' in the address contains "Suite").
    """
    print("\n--- Task 4: Data Filtering ---")

    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            users = response.json()

            print("Users living in a Suite:")

            for user in users:
                suite = user["address"]["suite"]

                if "Suite" in suite:
                    print(user["name"])

        else:
            print("Failed to fetch users.")

    except requests.exceptions.RequestException as e:
        print("Network Error:", e)


def task_5_integration_report():
    """
    TASK 5: The Integration Challenge
    Goal: Fetch API data and save it to a local file.
    Instructions:
    1. Fetch data from: https://jsonplaceholder.typicode.com/posts/1
    2. Extract the 'title' and 'body'.
    3. Save this information into a file named 'api_report.txt' in a 
       clean, readable format.
    4. Print "Report Generated" once finished.
    """
    print("\n--- Task 5: Integration Report ---")

    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            title = data["title"]
            body = data["body"]

            # Write report to file
            with open("api_report.txt", "w") as file:
                file.write("API REPORT\n")
                file.write("=" * 30 + "\n")
                file.write(f"Title: {title}\n\n")
                file.write("Body:\n")
                file.write(body)

            print("Report Generated")

        else:
            print("Failed to fetch post.")

    except requests.exceptions.RequestException as e:
        print("Network Error:", e)


if __name__ == "__main__":
    task_1_append_logger()
    task_2_word_count_utility()
    task_3_api_status_checker()
    task_4_data_filtering()
    task_5_integration_report()
    pass