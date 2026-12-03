import json
from pathlib import Path

from evidence_bound_ai_evaluation_harness.fidelity import check_packet


def test_chart_attachment_routing():
    folder = Path(__file__).resolve().parents[1] / "benchmarks" / "chart_attachment"
    packet = json.loads((folder / "packet.json").read_text(encoding="utf-8"))
    expected = json.loads((folder / "expected.json").read_text(encoding="utf-8"))
    result = check_packet(packet)
    assert result["summary"] == {"total": 8, "matched": 2, "needs_review": 6}
    assert {r["claim_id"]: r["reason"] for r in result["results"]} == expected
    assert result["results"][0]["event"] == {"key": "pa_attachment:36", "state": "completed"}
