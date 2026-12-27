
from pathlib import Path

from fastapi import APIRouter, HTTPException

from firewall_engine.firewall_reader import (
    FirewallReader,
    FirewallParseError,
)
from firewall_engine.policy_engine import SimulatedPacket
from firewall_engine.default_policy import build_default_policy

from backend.schemas.firewall import (
    FirewallSnapshot,
    PacketEvaluationRequest,
    PacketEvaluationResponse,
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
            detail="Firewall output file not found."
        )

    except FirewallParseError as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc)
        )


@router.post("/evaluate", response_model=PacketEvaluationResponse)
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
        raise HTTPException(
            status_code=422,
            detail=str(exc)
        )
