"""
Central configuration for the banking project E2E tests.
Single source of truth for URLs, timeouts, and environment.
"""

from dataclasses import dataclass
from typing import Final


@dataclass(frozen=True)
class Settings:
    """Immutable test settings."""

    base_url: str
    default_timeout_ms: int
    navigation_timeout_ms: int

    @classmethod
    def from_env(cls) -> "Settings":
        """Build settings from environment (optional)."""
        import os
        return cls(
            base_url=os.getenv(
                "BANKING_BASE_URL",
                "https://www.globalsqa.com/angularJs-protractor/BankingProject",
            ),
            default_timeout_ms=int(os.getenv("PLAYWRIGHT_TIMEOUT_MS", "10000")),
            navigation_timeout_ms=int(os.getenv("PLAYWRIGHT_NAV_TIMEOUT_MS", "15000")),
        )


# Module-level singleton for easy import
SETTINGS: Final[Settings] = Settings.from_env()
