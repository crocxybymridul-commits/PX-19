
"""Compatibility entry point for the Father PADMIN web panel."""

from webpage import (
    app,
    run_webpanel,
    start_webpanel_thread,
    reset_web_credentials,
)

__all__ = [
    "app",
    "run_webpanel",
    "start_webpanel_thread",
    "reset_web_credentials",
]

