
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


class FirewallRuleCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    rule_id: str = Field(min_length=1, max_length=50)
    name: str = Field(min_length=1, max_length=100)
    source: str
    destination: str
    protocol: Literal["tcp", "udp", "icmp", "any"]
    action: Literal["ALLOW", "DENY"]
    destination_port: Optional[int] = Field(default=None, ge=1, le=65535)
    priority: int = Field(default=100, ge=0)


class FirewallRuleResponse(BaseModel):
    rule_id: str
    name: str
    source: str
    destination: str
    protocol: str
    action: str
    destination_port: Optional[int]
    priority: int
    

class TrafficEventResponse(BaseModel):
    id: int
    source_ip: str
    destination_ip: str
    protocol: Literal["tcp", "udp", "icmp"]
    destination_port: Optional[int]
    decision: Literal["ALLOW", "DENY"]
    rule_id: Optional[str]
    rule_name: str
    reason: str
    timestamp: str
