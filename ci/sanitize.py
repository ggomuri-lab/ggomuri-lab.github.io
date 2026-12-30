"""On GitHub there is no holdings list to compare against (it never leaves the PC)."""
import re

HOLDING_CONTEXT = re.compile(r"(?!)")


class Cleaner:
    pattern = None
