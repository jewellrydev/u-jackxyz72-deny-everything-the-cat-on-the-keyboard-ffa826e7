"""Deny Everything: The Cat on the Keyboard.

One-frame picture entry: an orange cat caught sitting on the keyboard,
paw still planted on the keys, wearing its most innocent denying face,
while the monitor behind it shows the gibberish email it just sent to
the boss -- "MESSAGE SENT", and now "boss is typing...".

The artwork is pre-rendered (art.png, 1024x1024) and this entrypoint
only copies it to the harness artifact path, standard library only.
"""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art.png")
DST = "/output/entry.png"


def main():
    src = SRC
    if not os.path.exists(src):  # harness may run from the repo root
        src = os.path.join(os.getcwd(), "art.png")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(src, DST)
    assert os.path.getsize(DST) == os.path.getsize(src)


if __name__ == "__main__":
    main()
