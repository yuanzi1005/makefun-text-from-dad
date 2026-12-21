# Entry for "Text From Dad" on make.fun.
#
# The reply is pure dad: no link needed, no manual read,
# just duct tape, a kitchen tool used as a real tool, and
# total confidence. It sounds like a dad answering his kid
# by text, blunt first and funny second, and the whole
# line stays comfortably under the 160 character limit.
# Revised once: kept the dad blunt, never apologetic.
import os

ENTRY = (
    "Son, I do not need the link. I already fixed it with "
    "duct tape, a butter knife, and the confidence of a man "
    "who has never read instructions."
)


def emit() -> None:
    """Write the entry where the harness looks, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
