import os
import re

USER = re.compile(r"^[a-z0-9_]{1,32}$")


def _check(user, filename):
    if not USER.match(user):
        raise ValueError("bad user name")
    if os.path.basename(filename) != filename or filename in ("", ".", ".."):
        raise ValueError("bad file name")


def save_upload(root, user, filename, data):
    """Store data as filename in the user's folder."""
    _check(user, filename)
    folder = os.path.join(root, user)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, filename), "wb") as f:
        f.write(data)


def read_upload(root, user, filename):
    """The bytes of a file the user uploaded. FileNotFoundError when there is none."""
    _check(user, filename)
    with open(os.path.join(root, user, filename), "rb") as f:
        return f.read()
