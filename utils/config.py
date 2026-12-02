"""Small helpers for reading runtime settings from environment variables."""

import os

from utils.logger import setup_logger

logger = setup_logger(__name__)


def env_int(name: str, default: int, minimum: int = 1) -> int:
    """Read a whole-number setting from the environment.

    Returns ``default`` when the variable is unset or empty. A value that is not
    a whole number, or is below ``minimum``, is ignored with a warning and the
    default is used instead, so a typo in a deployment config cannot stop the
    bot from starting.
    """
    raw = os.getenv(name, "").strip()
    if not raw:
        return default
    try:
        value = int(raw)
    except ValueError:
        logger.warning(f"{name}={raw!r} is not a whole number; using {default}")
        return default
    if value < minimum:
        logger.warning(f"{name}={value} is below {minimum}; using {default}")
        return default
    return value
