"""CertPepper content pack."""

from pathlib import Path


def get_content_root() -> Path:
    """Return this package's CertPepper content root."""
    return Path(__file__).parent / "content"
