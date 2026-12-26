"""Offline verification and receipt-parity audit suite for BW-TGB-PRISM (NeurIPS TGB)."""
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
README = ROOT / "README.md"


def test_01_all_4_datasets_and_scale_parity():
    s = json.loads((RES / "tgb_prism_summary.json").read_text(encoding="utf-8"))
    assert s["total_edges_evaluated_across_4_graphs"] == 28308745
    assert s["total_official_test_queries"] == 4174626
    assert s["evaluation_integrity"]["all_4_op16_future_corruption_diffs_exact_zero"] is True
    for ds in ["tgbn-trade", "tgbl-wiki", "tgbl-review", "tgbl-coin"]:
        assert ds in s["datasets"]


def test_02_bit_exact_future_corruption_proofs():
    s = json.loads((RES / "tgb_prism_summary.json").read_text(encoding="utf-8"))
    assert s["datasets"]["tgbn-trade"]["op16_future_corruption_max_abs_diff"] == 0.0
    for ds in ["tgbl-wiki", "tgbl-review", "tgbl-coin"]:
        proof = s["datasets"][ds]["op16_future_corruption_proof"]
        assert proof["past_max_abs_diff"] == 0.0
        assert proof["post_cut_max_abs_diff"] > 0.0


def test_03_per_dataset_json_matches_master_summary():
    s = json.loads((RES / "tgb_prism_summary.json").read_text(encoding="utf-8"))
    mapping = {
        "tgbn-trade": "tgbn_trade_summary.json",
        "tgbl-wiki": "tgbl_wiki_summary.json",
        "tgbl-review": "tgbl_review_summary.json",
        "tgbl-coin": "tgbl_coin_summary.json",
    }
    for ds, fn in mapping.items():
        sub = json.loads((RES / fn).read_text(encoding="utf-8"))
        if ds == "tgbn-trade":
            assert np.isclose(sub["ablations"]["BW_TGB_PRISM_Full"]["test_ndcg10"],
                              s["datasets"][ds]["ablations"]["BW_TGB_PRISM_Full"]["test_ndcg10"], atol=1e-9)
        else:
            assert np.isclose(sub["official_test_mrr"]["BW_TGB_PRISM_Full"],
                              s["datasets"][ds]["official_test_mrr"]["BW_TGB_PRISM_Full"], atol=1e-9)


def test_04_dashboard_readme_and_protocol_disclosure():
    assert (RES / "tgb_prism_dashboard.png").stat().st_size > 50_000
    assert (RES / "official_tgb_leaderboards_live.json").stat().st_size > 5_000
    txt = README.read_text(encoding="utf-8")
    for tok in ["[per-timestamp]", "0.860484", "0.828203", "0.348525", "0.797351", "0.804934"]:
        assert tok in txt, f"Missing {tok} in README"
