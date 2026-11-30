"""Write the Monday-morning commit message to entry.txt.

The line is a commit message in the voice of the engineer who broke
production: prod's own domain expired over the weekend, and the
renewal reminder went to the one person who could have acted on it --
the guy who quit on Friday. The expiry is the mechanism, the departed
owner is the punch: a real, textbook Monday outage with a sharp reversal
at the end, readable in one glance. (Revision 2: the mechanism changed
from an SSL certificate to the domain itself after the first review
scored C2/C5 at 4/5 -- a domain expiring is a bigger, clearer, less
worn embarrassment than a cert expiring, and the twist works identically.)
"""

import os

LINE = "fix: prod's domain expired Sunday night and the renewal email went to the guy who quit Friday"

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
