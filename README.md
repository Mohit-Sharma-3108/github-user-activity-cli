# GitHub User Activity CLI

A simple command-line application that fetches and displays the recent public activity of any GitHub user using the GitHub REST API.

This project was built using only Python's standard library as part of my backend engineering learning journey. The goal was to become comfortable working with REST APIs, handling JSON responses, implementing a CLI, and dealing with common HTTP and network errors.

---

## Features

* Fetches the recent public activity of any GitHub user.
* Displays activity in a human-readable format.
* Supports the following GitHub event types:

  * PushEvent
  * IssuesEvent
  * PullRequestEvent
  * WatchEvent
  * ForkEvent
  * CreateEvent
* Handles users with no recent public activity.
* Handles invalid GitHub usernames.
* Handles network connectivity issues.
* Handles GitHub API rate limiting.
* Built entirely using Python's standard library (`urllib`, `json`, `sys`).

---

## Technologies Used

* Python 3
* `urllib.request`
* `urllib.error`
* `json`
* `sys`

No external libraries or frameworks were used.

---

## Project Structure

```
.
├── github_activity.py
├── README.md
└── .gitignore
```

---

## How to Run

Clone the repository and navigate to the project directory.

```bash
python github_activity.py <github_username>
```

Example:

```bash
python github_activity.py torvalds
```

Example output:

```
Pushed commits to 'torvalds/linux'
Closed a pull request in 'torvalds/GuitarPedal'
Created branch named 'feature-x' in 'username/repository'
```

---

## Design Decisions

### Standard Library Only

The project intentionally uses Python's built-in libraries instead of third-party packages such as `requests`. This helped me understand how HTTP requests and responses work under the hood.

### API-First Development

Before writing the formatting logic, I explored the GitHub API responses to understand the structure of each event type and identify the fields required for displaying meaningful output.

### Graceful Error Handling

Instead of allowing the program to terminate unexpectedly, common failure scenarios are handled explicitly, including:

* Invalid GitHub usernames
* No internet connection
* GitHub API rate limiting
* Users with no recent public activity

### Selective Event Support

The GitHub Events API supports many event types. For this project, I implemented the most commonly encountered events while providing a foundation that can be easily extended in the future.

---

## Testing

The application was manually tested against multiple scenarios.

| Scenario                              | Status |
| ------------------------------------- | ------ |
| Valid user with recent activity       | ✅      |
| User with no recent public activity   | ✅      |
| Invalid GitHub username               | ✅      |
| No internet connection                | ✅      |
| Incorrect CLI arguments               | ✅      |
| Multiple repositories and event types | ✅      |

Users used during testing included:

* `torvalds`
* `krishnaik06`
* `karpathy`
* `kamranahmedse`
* Invalid usernames for HTTP 404 handling

---

## What I Learned

This project helped me gain practical experience with:

* Building command-line applications
* Making HTTP requests
* Working with REST APIs
* Parsing nested JSON responses
* Handling HTTP and network errors
* Understanding API documentation
* Converting API responses into user-friendly output
* Writing cleaner, modular Python code

---

## Future Improvements

Some possible enhancements include:

* Support additional GitHub event types.
* Display timestamps in a more readable format.
* Add colored terminal output.
* Package the project so it can be installed using `pip`.
* Add automated unit tests.
* Use the GitHub authentication token to increase API rate limits.

---

## Acknowledgements

This project is based on the GitHub User Activity project from roadmap.sh and was implemented as part of my backend engineering learning roadmap.
The link of the project file is: https://roadmap.sh/projects/github-user-activity
