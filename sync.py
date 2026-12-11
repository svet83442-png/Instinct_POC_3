"""Minimal placeholder for the Atlas archive sync service."""

import os


def configured() -> bool:
    return bool(os.environ.get("ATLAS_SYNC_API_KEY"))
