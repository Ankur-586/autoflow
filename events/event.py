from dataclasses import dataclass, field

from datetime import datetime, timezone

@dataclass
class Event:
    """
    Represents an immutable event in the AutoFlow system.

    An Event is a fact — something that has already happened.
    It contains no business logic and should not be modified once created.
    """
    type: str
    payload: dict
    timestamp: datetime = field(default_factory=lambda)
    # timestamp: datetime.now(timezone.utc)
    
e1 = Event('xyz',{'1':'2'},'12:00')
print(e1.__repr__())