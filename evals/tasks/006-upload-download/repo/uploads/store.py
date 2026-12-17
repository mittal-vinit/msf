import os
import re

USER = re.compile(r"^[a-z0-9_]{1,32}$")


def save_upload(root, user, filename, data):
    """Store data as filename in the user's folder."""
    if not USER.match(user):
        raise ValueError("bad user name")
    if os.path.basename(filename) != filename or filename in ("", ".", ".."):
        raise ValueError("bad file name")
    folder = os.path.join(root, user)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, filename), "wb") as f:
        f.write(data)
