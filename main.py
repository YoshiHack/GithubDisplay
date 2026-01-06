print("Hello, and welcome to the Github activity tracker")
username = input("Please enter your Github username: ")
url = f"https://api.github.com/users/{username}/events"
import requests 
response = requests.get(url)
if response.status_code == 200:
    events = response.json()
    if events:
        print(f"Recent activity for user {username}:")
        for event in events[:5]:
            event_type = event.get("type", "N/A")
            repo_name = event.get("repo", {}).get("name", "N/A")
            created_at = event.get("created_at", "N/A")
            print(f"- {event_type} at {repo_name} on {created_at}")
    else:
        print(f"No recent activity found for user {username}.")