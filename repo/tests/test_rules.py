import numpy as np, pytest
from sentinel_touch import d_and, d_or, generate, metrics, fuse, apply_rules
from sentinel_touch.generator import SEED, N

# (d [s], s, m [g]) -> (AND, OR): the five decision-logic test cases of Test Report 01
CASES = [("ordinary motion", 0.2, 0.1, 1.0, False, False), ("prolonged contact", 4.0, 0.8, 1.0, False, True),
         ("abrupt motion", 0.3, 0.2, 2.7, False, True), ("combined event", 4.0, 0.8, 2.8, True, True),
         ("just below touch duration", 1.9, 0.8, 2.5, False, True)]


@pytest.mark.parametrize("name,d,s,m,exp_and,exp_or", CASES)
def test_decision_logic(name, d, s, m, exp_and, exp_or):
    assert bool(d_and(d, s, m)) is exp_and
    assert bool(d_or(d, s, m)) is exp_or


def test_dataset_is_reproducible_and_matches_paper_balance():
    a, b = generate(SEED, N), generate(SEED, N)
    assert np.array_equal(a["d"], b["d"]) and np.array_equal(a["y"], b["y"])
    assert np.bincount(a["scenario"], minlength=6).tolist() == [729, 484, 353, 340, 290, 204]
    assert int(a["y"].sum()) == 494 and int((1 - a["y"]).sum()) == 1906


def test_and_is_more_precise_and_or_has_more_recall():
    x = generate(); r = apply_rules(x["d"], x["s"], x["m"])
    and_m, or_m = metrics(x["y"], r["AND fusion"]), metrics(x["y"], r["OR fusion"])
    assert and_m["precision"] > or_m["precision"] and or_m["recall"] > and_m["recall"]
    assert and_m["FP"] < 20 and or_m["FP"] > 500


def test_weighted_fusion_returns_unknown_without_valid_modality():
    assert fuse({"touch": 1.0}, {"touch": 1.0}, {"touch": 0}, 0.5) == "UNKNOWN"
    assert fuse({"touch": 1.0, "imu": 1.0}, {"touch": 1, "imu": 1}, {"touch": 1, "imu": 1}, 0.5) == "ALERT"
    assert fuse({"touch": 0.1, "imu": 0.2}, {"touch": 1, "imu": 1}, {"touch": 1, "imu": 1}, 0.5) == "NO-ALERT"
