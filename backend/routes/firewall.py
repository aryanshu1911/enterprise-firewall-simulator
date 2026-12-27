
from pathlib import Path

from fastapi import APIRouter, HTTPException, status

from firewall_engine.firewall_reader import (
    FirewallReader,
    FirewallParseError,
)
from firewall_engine.policy_engine import (
    SimulatedPacket,
    FirewallRule,
    DuplicateRuleError,
)
from firewall_engine.default_policy import build_default_policy

from backend.schemas.firewall import (
    FirewallSnapshot,
    PacketEvaluationRequest,
    PacketEvaluationResponse,
    FirewallRuleCreateRequest,
    FirewallRuleResponse,
)


router = APIRouter(prefix="/api/v1/firewall", tags=["Firewall"])

reader = FirewallReader()
policy_engine = build_default_policy()

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FIREWALL_OUTPUT = PROJECT_ROOT / "data" / "nftables_sample.txt"


@router.get("/counters", response_model=FirewallSnapshot)
def get_firewall_counters():
    try:
        raw_output = FIREWALL_OUTPUT.read_text(encoding="utf-8")
        return reader.get_snapshot(raw_output)

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Firewall output file not found.",
        )

    except FirewallParseError as exc:
        raise HTTPException(status_code=422, detail=str(exc))


@router.post(
    "/evaluate",
    response_model=PacketEvaluationResponse,
)
def evaluate_firewall_packet(packet_data: PacketEvaluationRequest):
    try:
        packet = SimulatedPacket(
            source_ip=packet_data.source_ip,
            destination_ip=packet_data.destination_ip,
            protocol=packet_data.protocol,
            destination_port=packet_data.destination_port,
        )

        return policy_engine.evaluate(packet)

    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))


@router.get(
    "/rules",
    response_model=list[FirewallRuleResponse],
)
def get_firewall_rules():
    return policy_engine.list_rules()


@router.post(
    "/rules",
    response_model=FirewallRuleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_firewall_rule(rule_data: FirewallRuleCreateRequest):
    try:
        rule = FirewallRule(**rule_data.model_dump())
        policy_engine.add_rule(rule)
        return rule

    except DuplicateRuleError as exc:
        raise HTTPException(status_code=409, detail=str(exc))

    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))


@router.delete("/rules/{rule_id}")
def delete_firewall_rule(rule_id: str):
    try:
        removed_rule = policy_engine.remove_rule(rule_id)

        return {
            "message": "Firewall rule deleted successfully.",
            "rule_id": removed_rule.rule_id,
        }

    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
