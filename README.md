# GH Unfollower

[![made-with-python](https://img.shields.io/badge/Made%20with-Python-1f425f.svg)](https://www.python.org/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

My GitHub homepage got so messy these years that I couldn't keep track of my favorite users and their repos anymore. so I decided to write a script that unfollows all the users who are not following me back and have a fresh start. I hope you'll find it useful too.
A follow feature is added to follow the users who follow you but you dont follow back them yet.

<img src="assets/gh_unfollow.png" alt="GH Un/Follower Terminal" width="700">


## Getting Started

To use this script, you'll need a GitHub Token with the necessary permissions to unfollow users. Follow these steps:

1. Go to your GitHub settings [here](https://github.com/settings/tokens?type=beta).
2. Generate a new token with the required unfollow permissions.
3. Insert the generated token in the code.



## GitHub Personal Access Token (Required)

This tool uses the **GitHub REST API**, which requires authentication via a **Personal Access Token (PAT)**.

---

### Step 1: Create a GitHub Token

1. Go to **GitHub → Settings**
2. Open **Developer settings**
3. Click **Personal access tokens**
4. Select **Fine-grained tokens**
5. Click **Generate new token**

---

### Step 2: Configure Token Permissions

When creating the token, set the following options:

- **Resource owner**: *Your GitHub account*
- **Repository access**: *No repository access*
- **Expiration**: *Recommended (e.g., 30 days)*

#### Required permissions

Under **Account permissions**, enable:

-**Followers**
  -**Read and write**

This permission is required to:
- Read your followers and following lists
- Follow or unfollow users on your behalf

>  No other permissions are required.

---

### Security Notes

-  Do **not** commit your token to GitHub
-  Do **not** share your token publicly
-  Rotate the token if it is ever exposed
-  Keep permissions minimal

You're all set! Run the script and enjoy a cleaner GitHub homepage.

## Contribution

Feel free to contribute in any way possible.
