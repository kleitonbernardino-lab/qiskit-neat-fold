# -*- coding: utf-8 -*-
"""Unit and WSGI integration tests for public IBM Heron r2 presets and hardware receipts."""

import hashlib
import io
import json
from pathlib import Path

from qiskit_neat_fold.preflight import HERON_R2_CALIBRATION_PRESETS, NeatCliffordPreflight

REPO_ROOT = Path(__file__).resolve().parent.parent


def _wsgi_call(app_fn, method: str, path: str, body_dict: dict | None = None):
    raw = json.dumps(body_dict).encode("utf-8") if body_dict is not None else b""
    environ = {
        "REQUEST_METHOD": method,
        "PATH_INFO": path,
        "QUERY_STRING": "",
        "CONTENT_LENGTH": str(len(raw)),
        "wsgi.input": io.BytesIO(raw),
    }
    captured = {}

    def start_response(status, headers):
        captured["status"] = status
        captured["headers"] = dict(headers)

    body = b"".join(app_fn(environ, start_response))
    return captured["status"], captured["headers"], body


def test_preflight_from_preset_public_calibrations():
    kingston = NeatCliffordPreflight.from_preset("ibm_kingston")
    best_edge = NeatCliffordPreflight.from_preset("ibm_kingston_best_edge")
    marrakesh = NeatCliffordPreflight.from_preset("ibm_marrakesh")

    assert kingston.avg_2q_error == HERON_R2_CALIBRATION_PRESETS["ibm_kingston"]["avg_2q_error"]
    assert best_edge.avg_2q_error < kingston.avg_2q_error
    assert "public_csv:ibm_marrakesh" in marrakesh.calibration_source

    raised = False
    try:
        NeatCliffordPreflight.from_preset("unknown_backend")
    except ValueError as exc:
        raised = "Unknown calibration preset" in str(exc)
    assert raised


def test_hardware_receipt_fixture_sha256_and_svgs():
    receipt_path = REPO_ROOT / "docs" / "receipts" / "ibm_kingston_dc5o8c6q4uuc73aajg9g.json"
    assert receipt_path.exists()
    data = json.loads(receipt_path.read_text(encoding="utf-8"))

    stored_sha = data.pop("receipt_sha256")
    canonical = json.dumps(data, sort_keys=True, separators=(",", ":")).encode("utf-8")
    assert hashlib.sha256(canonical).hexdigest() == stored_sha

    assert data["job_id"] == "dc5o8c6q4uuc73aajg9g"
    assert data["backend"] == "ibm_kingston"
    assert data["shots_per_pub"] == 1024
    assert data["benchmarks"]["item_0_valid_2round_z_stabilizer"]["measured_quiet_syndrome_pct"] == 98.14
    assert data["benchmarks"]["item_1_corrupted_no_reset_circuit"]["measured_quiet_syndrome_pct"] == 46.09

    for svg_name in ("heron_r2_preflight_vs_hardware.svg", "heron_r2_mcmr_window_2180ns.svg"):
        svg_path = REPO_ROOT / "docs" / "receipts" / svg_name
        assert svg_path.exists()
        svg_text = svg_path.read_text(encoding="utf-8")
        assert "<svg " in svg_text and "</svg>" in svg_text


def test_wsgi_receipt_svg_and_preflight_presets():
    import sys

    sys.path.insert(0, str(REPO_ROOT))
    import index as root_app

    # 1. GET /api/receipt
    status, headers, body = _wsgi_call(root_app.app, "GET", "/api/receipt")
    assert status.startswith("200")
    receipt = json.loads(body.decode("utf-8"))
    assert receipt["job_id"] == "dc5o8c6q4uuc73aajg9g"
    assert receipt["receipt_sha256"] == "51ba0a579b5675ed1ec55ac1f228106d2c51562207f839aa5cde01d609881088"

    # 2. GET static SVGs
    for svg_name in ("heron_r2_preflight_vs_hardware.svg", "heron_r2_mcmr_window_2180ns.svg"):
        st, hdrs, svg_bytes = _wsgi_call(root_app.app, "GET", f"/docs/receipts/{svg_name}")
        assert st.startswith("200")
        assert "image/svg+xml" in hdrs["Content-Type"]
        assert b"<svg" in svg_bytes

    # 3. POST /api/preflight with public calibration presets
    s1, _, b1 = _wsgi_call(
        root_app.app,
        "POST",
        "/api/preflight",
        {"depth": 120, "num_1q": 250, "num_2q": 80, "num_measured_qubits": 2, "shots": 4096, "preset": "ibm_kingston"},
    )
    s2, _, b2 = _wsgi_call(
        root_app.app,
        "POST",
        "/api/preflight",
        {"depth": 120, "num_1q": 250, "num_2q": 80, "num_measured_qubits": 2, "shots": 4096, "preset": "ibm_kingston_best_edge"},
    )
    assert s1.startswith("200") and s2.startswith("200")
    d1, d2 = json.loads(b1), json.loads(b2)
    assert d1["preset"] == "ibm_kingston"
    assert "public_csv:ibm_kingston" in d1["calibration_source"]
    assert d2["estimated_retention"] > d1["estimated_retention"]

    # 4. Reject unknown preset cleanly with 400
    s_bad, _, _ = _wsgi_call(
        root_app.app,
        "POST",
        "/api/preflight",
        {"depth": 10, "num_1q": 10, "num_2q": 2, "num_measured_qubits": 2, "preset": "invalid_chip"},
    )
    assert s_bad.startswith("400")
