from dataclasses import dataclass, field

from datetime import datetime, timezone

from typing import Any

@dataclass
class Event:
    """
    Represents an immutable event in the AutoFlow system.

    An Event is a fact — something that has already happened.
    It contains no business logic and should not be modified once created.
    """
    type: str
    payload: dict[str, Any]
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    
    """
    https://docs.python.org/3/library/dataclasses.html
    
    Field: timestamp
    ==========================
    Use default_factory with a callable to ensure a fresh timestamp
    is generated for each object.

    Explanation:
    - default_factory expects a callable (a function) that returns the default value.
    - Using a lambda or a function ensures that datetime.now(timezone.utc)
    is executed each time a new object is created.
    - If you pass datetime.now(timezone.utc) directly (without lambda), it is
    executed once at class definition time, and all instances would
    either share the same timestamp or raise TypeError (because default_factory
    expects a callable).

    Correct usage:
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    """

    
'''
test the code outside the events module 
event = Event(
    type="renewal_due",
    payload={"days_left": 2, "email": "test@example.com"}
)
print(event)
'''