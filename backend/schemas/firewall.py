
from datetime import datetime

from pydantic import BaseModel, Field


class CounterData(BaseModel):
    packets: int = Field(ge=0)
    bytes: int = Field(ge=0)


class FirewallCounters(BaseModel):
    established_related: CounterData
    lan_to_dmz: CounterData
    dropped: CounterData


class FirewallSnapshot(BaseModel):
    timestamp: datetime
    counters: FirewallCounters
