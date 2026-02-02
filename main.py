import requests
import sys

# =========================
# BANNER
# =========================

def print_banner() -> None:
    banner = r"""
   ██████╗ ██╗  ██╗    ██╗   ██╗███╗   ██╗
  ██╔════╝ ██║  ██║    ██║   ██║████╗  ██║
  ██║  ███╗███████║    ██║   ██║██╔██╗ ██║
  ██║   ██║██╔══██║    ██║   ██║██║╚██╗██║
  ╚██████╔╝██║  ██║    ╚██████╔╝██║ ╚████║
   ╚═════╝ ╚═╝  ╚═╝     ╚═════╝ ╚═╝  ╚═══╝

        GitHub Un/Follower Manager
        --------------------------
        Follow back • Unfollow ghosts
    """
    print(banner)



# =========================
# CONFIGURATION
# =========================

 # don't forget to give your token the access for unfollowing and following users in github settings
 
TOKEN: str = "PASTE_YOUR_TOKEN_HERE"
BASE_URL: str = "https://api.github.com"

HEADERS: dict[str, str] = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}


# =========================
# paginated data handling
# =========================

def get_paginated_data(url: str) -> list:
    """
    Retrieve paginated data from a given GitHub API URL.

    Args:
        url (str): The GitHub API URL to retrieve data from.

    Returns:
        list: A list containing data retrieved from all paginated pages.
    """
    pages_remaining: bool = True
    data: list = []

    while pages_remaining:
        r: requests.Response = requests.get(url, headers=HEADERS)
        data += r.json()

        if r.links.get("next"):
            url = r.links["next"]["url"]
        else:
            pages_remaining = False

    return data



# =========================
# GITHUB DATA FUNCTIONS
# =========================

def get_followers() -> list:
    url = f"{BASE_URL}/user/followers?per_page=100"
    users = get_paginated_data(url)
    return [user["login"] for user in users]


def get_followings() -> list:
    url = f"{BASE_URL}/user/following?per_page=100"
    users = get_paginated_data(url)
    return [user["login"] for user in users]


def get_ghost_users() -> list:
    followers = set(get_followers())
    followings = set(get_followings())
    return sorted(followings - followers)


def get_users_i_dont_follow_back() -> list:
    followers = set(get_followers())
    followings = set(get_followings())
    return sorted(followers - followings)


# =========================
# ACTIONS
# =========================

def unfollow_user(username: str) -> None:
    url = f"{BASE_URL}/user/following/{username}"
    r = requests.delete(url, headers=HEADERS)

    if r.status_code == 204:
        print(f"[+] Unfollowed {username}")
    elif r.status_code == 404:
        print(f"[!] {username} not found or already unfollowed")
    else:
        print(f"[!] Failed to unfollow {username}: {r.status_code}")


def follow_user(username: str) -> bool:
    url = f"{BASE_URL}/user/following/{username}"

    # attempt follow
    r = requests.put(url, headers=HEADERS)

    if r.status_code not in (204, 304):
        print(f"[!] Failed to follow {username}: {r.status_code}")
        return False

    # Verify follow happend
    verify = requests.get(url, headers=HEADERS)

    if verify.status_code == 204:
        print(f"[+] Followed {username}")
        return True
    else:
        print(f"[!] {username} cannot be followed (account disabled/restricted)")
        return False


# =========================
# MENU LOOP
# =========================

def main() -> None:
    print_banner()

    try:
        while True:
            print("""
MENU OPTIONS:
0. Exit
1. List Followers
2. List Followings
3. List Users Not Following Back
4. Unfollow Users Not Following Back
5. List Users I Don’t Follow Back
6. Follow Users Who Follow Me Back
""")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                followers = get_followers()
                for user in followers:
                    print(user)
                print(f"\nTotal followers: {len(followers)}")

            elif choice == "2":
                followings = get_followings()
                for user in followings:
                    print(user)
                print(f"\nTotal followings: {len(followings)}")

            elif choice == "3":
                ghosts = get_ghost_users()
                if ghosts:
                    for user in ghosts:
                        print(user)
                    print(f"\n{len(ghosts)} users are not following you back.")
                else:
                    print("\nCongrats! You have no ghost users.")

            elif choice == "4":
                ghosts = get_ghost_users()
                if not ghosts:
                    print("\nCongrats! You have no ghost users.")
                    continue

                print("\nUsers to be unfollowed:")
                for user in ghosts:
                    print(user)

                confirm = input(
                    f"\nUnfollow {len(ghosts)} users? (y/n): "
                ).lower()

                if confirm != "y":
                    print("Operation cancelled.")
                    continue

                for user in ghosts:
                    unfollow_user(user)

            elif choice == "5":
                users = get_users_i_dont_follow_back()
                if users:
                    for user in users:
                        print(user)
                    print(f"\n{len(users)} users follow you, but you don’t follow them back.")
                else:
                    print("\nYou already follow everyone who follows you.")

            elif choice == "6":
                users = get_users_i_dont_follow_back()
                if not users:
                    print("\nYou already follow everyone who follows you.")
                    continue

                print("\nUsers to follow back:")
                for user in users:
                    print(user)

                confirm = input(
                    f"\nFollow {len(users)} users? (y/n): "
                ).lower()

                if confirm != "y":
                    print("Operation cancelled.")
                    continue

                for user in users:
                    follow_user(user)

            elif choice == "0":
                print("Bye!")
                sys.exit(0)

            else:
                print("Invalid option.")

            print("\n" + "=" * 50)

    except KeyboardInterrupt:
        print("\nInterrupted. Bye!")
        sys.exit(0)
        
# =========================
# ENTRY POINT
# =========================

if __name__ == "__main__":
    main()
        
