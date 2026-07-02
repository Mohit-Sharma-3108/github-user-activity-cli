import sys
from urllib.request import urlopen
import json
from urllib.error import HTTPError, URLError

def capture_input_and_validate():
    username_list = sys.argv
    if len(username_list) != 2:
        raise ValueError("Too many or too few arguments passed. Please enter only the username of the relevant user.")
    return username_list

def fetch_and_decode_response(url: str):
    try:
        data = urlopen(url).read()
        json_string = data.decode("utf-8")
        events = json.loads(json_string)

        return events
    
    except HTTPError as e:
        if e.code == 404:
            print("User doesn't exist")
        elif e.code == 403:
            print("Github API rate limit exceeded")
        else:
            print(f"HTTP error: {e.code}")
        return None
    
    except URLError:
        print(f"No internet connection")
        return None
    
def format_events(event):
    event_type = event["type"]
    repo = event["repo"]["name"]
    payload = event["payload"]
    action = payload.get("action")
    if event_type == "PushEvent":
        commits = payload.get("commits")
        if commits:
            print(f"Pushed '{len(commits)}' commits to '{repo}'")
        else:
            print(f"Pushed commits to '{repo}'")
    elif event_type == "IssuesEvent":
        if action:
            print(f"'{action}' an issue in '{repo}'")
    elif event_type == "PullRequestEvent":
        if action:
            print(f"'{action}' a pull request in '{repo}'")
    elif event_type == "WatchEvent":
        if action:
            print(f"'{action}' '{repo}'")
    elif event_type == "ForkEvent":
        if action:
            print(f"'{action}' '{repo}'")
    elif event_type == "CreateEvent":
        description = payload.get("description")
        ref = payload.get("ref")
        ref_type = payload.get("ref_type")
        print(f"Created '{ref_type}' named '{ref}' in '{repo}' with description '{description}'")



def main():
    try:
        username_list = capture_input_and_validate()

    except ValueError as e:
        print(e)
        return None
    
    # Fetch response
    username = username_list[1]
    url = f"https://api.github.com/users/{username}/events"

    events = fetch_and_decode_response(url)
    # print(json.dumps(events, indent=2))

    if events is None:
        print("No response received from the API")
    elif events:
        for event in events:
            format_events(event)
    elif len(events) == 0:
        print(f"User {username} has no publicly available activity in the past 30 days")


if __name__ == "__main__":
    main()