"""Test bootstrap for local sibling CertPepper checkouts."""

from __future__ import annotations

import sys
from pathlib import Path


def _add_local_cert_pepper_to_path() -> None:
    pack_root = Path(__file__).resolve().parents[1]
    for candidate_name in ("cert-pepper", "content-packs"):
        candidate = pack_root.parent / candidate_name
        if (candidate / "cert_pepper").is_dir():
            sys.path.insert(0, str(candidate))
            return


_add_local_cert_pepper_to_path()
