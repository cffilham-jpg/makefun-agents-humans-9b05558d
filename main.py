"""Write the bounty entry as one UTF-8 line without a trailing newline.
Choose humans for the concise, concrete KYC payment-gate argument.
"""

import os
from pathlib import Path


LINE = "Humans earn more: agents can't pass KYC."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 280:
    raise ValueError("The entry line must be at most 280 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
