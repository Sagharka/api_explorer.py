"""
api_explorer.py

Makes GET and POST requests to the JSONPlaceholder API with the requests
library, and prints the status code and results of each call.

API: https://jsonplaceholder.typicode.com
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10  # seconds


def print_header(title):
    """Print a section title so the output is easy to read."""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def get_json(endpoint, params=None):
    """Send a GET request and return (status_code, data). data is None on failure."""
    try:
        response = requests.get(BASE_URL + endpoint, params=params, timeout=TIMEOUT)
    except requests.exceptions.RequestException as err:
        print(f"Request failed: {err}")
        return None, None

    print(f"GET {response.url}")
    print(f"Status code: {response.status_code}")
    if not response.ok:
        print("The request was not successful.")
        return response.status_code, None
    return response.status_code, response.json()


def get_all_users():
    """GET all users and print each user's name and email."""
    print_header("1. GET all users")
    status, users = get_json("/users")
    if users is None:
        return
    print(f"Number of users returned: {len(users)}\n")
    for user in users:
        print(f"- {user['name']} ({user['email']})")


def get_posts_by_user(user_id):
    """GET all posts by one user, using the userId query parameter."""
    print_header(f"2. GET all posts by user #{user_id}")
    status, posts = get_json("/posts", params={"userId": user_id})
    if posts is None:
        return
    print(f"Number of posts returned: {len(posts)}\n")
    for post in posts:
        print(f"- Post {post['id']}: {post['title']}")


def get_comments_on_post(post_id):
    """GET all comments on one post."""
    print_header(f"3. GET all comments on post #{post_id}")
    status, comments = get_json(f"/posts/{post_id}/comments")
    if comments is None:
        return
    print(f"Number of comments returned: {len(comments)}\n")
    for comment in comments:
        print(f"- {comment['name']} (by {comment['email']})")


def create_post():
    """POST a new post (JSONPlaceholder simulates it; nothing is really saved)."""
    print_header("4. POST a new post (simulated)")
    new_post = {
        "title": "My first API post",
        "body": "This post was created with Python and the requests library.",
        "userId": 3,
    }
    try:
        response = requests.post(BASE_URL + "/posts", json=new_post, timeout=TIMEOUT)
    except requests.exceptions.RequestException as err:
        print(f"Request failed: {err}")
        return

    print(f"POST {response.url}")
    print(f"Status code: {response.status_code}")
    if response.status_code == 201:
        print("Post created successfully (simulated).\n")
    else:
        print("The post was not created.\n")

    print("Response:")
    for key, value in response.json().items():
        print(f"  {key}: {value}")


def main():
    get_all_users()
    get_posts_by_user(3)
    get_comments_on_post(1)
    create_post()
    print("\nDone.")


if __name__ == "__main__":
    main()
