# -*- coding: utf-8 -*-
"""
Root Vercel / WSGI entrypoint re-exporting the single-source-of-truth implementation in `api.index`.
"""

from api.index import (
    HTML_PAGE,
    MAX_BODY_BYTES,
    _resolve_vercel_path,
    app,
    compute_preflight_metrics,
    handle_api_request,
    handler,
)

__all__ = [
    "HTML_PAGE",
    "MAX_BODY_BYTES",
    "_resolve_vercel_path",
    "app",
    "compute_preflight_metrics",
    "handle_api_request",
    "handler",
]
