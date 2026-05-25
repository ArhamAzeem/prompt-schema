from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass(frozen=True)
class PromptVersion:
    version: str
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
