
from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field, ConfigDict


class CounterData(BaseModel):
    packets: int = Field(ge=0)
    bytes: int = Field(ge=0)


class FirewallCounters(BaseModel):
    established_related: CounterData
    lan_to_dmz: CounterData
    lan_to_wan: CounterData
    dropped: CounterData
    nat_masquerade: CounterData


class FirewallSnapshot(BaseModel):
    timestamp: datetime
    counters: FirewallCounters


class PacketEvaluationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    source_ip: str
    destination_ip: str
    protocol: Literal["tcp", "udp", "icmp"]
    destination_port: Optional[int] = Field(default=None, ge=1, le=65535)


class PacketEvaluationResponse(BaseModel):
    decision: Literal["ALLOW", "DENY"]
    rule_id: Optional[str]
    rule_name: str
    reason: str
