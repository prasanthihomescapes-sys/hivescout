"""Evidence benchmark: real Chromium, local fixtures, no external services."""
import json
import time

import pytest

from hivescout.probe.web import ProbeConfig, run

EXPECTED = {
    ("/spinner", "timeout", "WEB002"),
    ("/mock", "offline", "WEB005"),
    ("/blank", "http500", "WEB001"),
    ("/stack", "offline", "WEB003"),
}


@pytest.mark.parametrize("trial", range(3))
def test_repeatable_browser_capabilities(tmp_path, trial):
    import fixture_server

    srv, url = fixture_server.start()
    started = time.monotonic()
    try:
        findings, meta = run(ProbeConfig(
            base_url=url,
            routes=["/good", "/spinner", "/mock", "/blank", "/stack"],
            out_dir=tmp_path,
            faults=["http500", "timeout", "offline"],
            personas=["desktop"],
            settle_ms=1200,
            hang_wait_ms=4500,
        ))
    finally:
        srv.shutdown()
        srv.server_close()
    observed = {(f.route, f.fault, f.rule) for f in findings}
    missed = EXPECTED - observed
    control_findings = {row for row in observed if row[0] == "/good"}
    coverage = [v for c in meta["coverage"].values() for v in c["faults"].values()]
    evidence = {
        "trial": trial + 1,
        "expected": sorted(EXPECTED),
        "observed": sorted(observed),
        "missed": sorted(missed),
        "healthy_control_findings": sorted(control_findings),
        "seeded_detection_rate": len(EXPECTED & observed) / len(EXPECTED),
        "coverage": coverage,
        "duration_seconds": round(time.monotonic() - started, 3),
    }
    (tmp_path / "capability-evidence.json").write_text(
        json.dumps(evidence, indent=2), encoding="utf-8"
    )
    print(json.dumps(evidence, sort_keys=True))
    assert len(coverage) == 15 and all(v == "exercised" for v in coverage), evidence
    assert not missed, evidence
    assert not control_findings, evidence
