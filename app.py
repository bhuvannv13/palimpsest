"""Entry point for hosted deployments (Hugging Face Spaces, Docker, any Python host)."""
import os
from pathlib import Path

from palimpsest.app import launch

# Use the trained head if it is shipped alongside the app.
probe = Path(os.getenv("PALIMPSEST_PROBE", "models/script_probe.joblib"))
launch(probe=str(probe) if probe.exists() else None)
