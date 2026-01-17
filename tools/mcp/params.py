from dataclasses import dataclass
from datetime import timedelta
from typing import Any, Dict, Optional


@dataclass
class SSEClientParams:
    """Parameters for SSE client connection."""

    url: str
    headers: Optional[Dict[str, Any]] = None
    timeout: Optional[float] = 1800  # 30 minutes (30 * 60 seconds)
    sse_read_timeout: Optional[float] = 60 * 30  # 30 minutes


@dataclass
class StreamableHTTPClientParams:
    """Parameters for Streamable HTTP client connection."""

    url: str
    headers: Optional[Dict[str, Any]] = None
    timeout: Optional[timedelta] = timedelta(seconds=1800)  # 30 minutes
    sse_read_timeout: Optional[timedelta] = timedelta(seconds=60 * 30)  # 30 minutes
    terminate_on_close: Optional[bool] = None
