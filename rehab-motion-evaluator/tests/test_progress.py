"""Edge cases for per-rep summaries and the adaptive target rules."""

from __future__ import annotations


from src.progress import TARGET_STEP_DEG, progress_trend, summarize_reps, suggest_target


def _rep(rom, peak, left=None, right=None):
    return {"rom_deg": rom, "peak_angle": peak, "duration_s": 2.0,
            "max_velocity": rom / 2, "left_peak": left, "right_peak": right}


def test_empty_log_gives_empty_summary():
    s = summarize_reps([])
    assert s["rep_count"] == 0
    assert s["avg_rom_deg"] is None and s["fatigue_rom_drop_pct"] is None


def test_single_rep_has_no_variability_or_fatigue():
    s = summarize_reps([_rep(80, 160)])
    assert s["avg_rom_deg"] == 80
    assert s["rom_variability_pct"] is None
    assert s["fatigue_rom_drop_pct"] is None


def test_fatigue_compares_first_and_last_third():
    # 6 reps: first third avg 100, last third avg 75 -> 25 % drop
    reps = [_rep(r, 150) for r in (100, 100, 90, 90, 75, 75)]
    assert summarize_reps(reps)["fatigue_rom_drop_pct"] == 25.0


def test_best_peak_depends_on_direction():
    reps = [_rep(60, 40), _rep(60, 30), _rep(60, 50)]
    assert summarize_reps(reps, "extend")["best_peak_angle"] == 50
    assert summarize_reps(reps, "flex")["best_peak_angle"] == 30


def test_symmetry_needs_both_sides():
    assert summarize_reps([_rep(60, 150, left=150)])["symmetry_gap_deg"] is None
    s = summarize_reps([_rep(60, 150, left=150, right=140), _rep(60, 150, left=152, right=144)])
    assert s["symmetry_gap_deg"] == 9.0


def _session(i, peak, score=90, reps=10):
    return {"id": i, "created_at": f"2026-12-0{i}", "exercise_key": "k",
            "total_reps": reps, "consistency_score": score,
            "rep_details": {"best_peak_angle": peak}}


FLEX = {"direction": "flex", "target_angle_threshold": 90.0,
        "ideal_min_angle": 30.0, "ideal_max_angle": 178.0}


def test_flex_patient_beating_target_gets_harder_lower_target():
    out = suggest_target([_session(i, 80) for i in (1, 2, 3)], FLEX)
    assert out["action"] == "increase_difficulty"
    assert out["suggested_target"] == 90.0 - TARGET_STEP_DEG


def test_flex_patient_struggling_gets_easier_target():
    out = suggest_target([_session(i, 100) for i in (1, 2, 3)], FLEX)
    assert out["action"] == "decrease_difficulty"
    assert out["suggested_target"] == 90.0 + TARGET_STEP_DEG


def test_low_consistency_blocks_a_harder_target():
    out = suggest_target([_session(i, 80, score=50) for i in (1, 2, 3)], FLEX)
    assert out["action"] == "keep"


def test_sessions_with_no_reps_do_not_count():
    sessions = [_session(1, 80), _session(2, 80), _session(3, 80, reps=0)]
    assert "2 so far" in suggest_target(sessions, FLEX)["reason"]


def test_progress_trend_keeps_order_and_fields():
    pts = progress_trend([_session(1, 80), _session(2, 85)], "flex")
    assert [p["session_id"] for p in pts] == [1, 2]
    assert pts[1]["best_peak_angle"] == 85.0
