"""Release settings for R17, as the scheduled job and the back office read them."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_JOURNAL = ROOT / "incident" / "journal.json"

WINDOW_START = "2026-03-08T00:00:00Z"
WINDOW_END = "2026-03-09T00:00:00Z"

# The pipeline profile the release job runs with (see settle.pipeline.profiles).
PROFILE = "release"

# Which route set the back office serves (see settle.web.app.build_app).
DEPLOYMENT = "production"


def journal_path() -> Path:
    """The journal every surface reads. SETTLE_JOURNAL points it at another capture."""
    return Path(os.environ.get("SETTLE_JOURNAL", DEFAULT_JOURNAL))
