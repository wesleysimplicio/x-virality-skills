#!/usr/bin/env python3
"""Compare predicted vs actual engagement on a posted X post."""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable

from ._paths import SKILL_DIR

DEFAULT_LOG_DIR = SKILL_DIR / "measurements"
SIGNAL_MAP: dict[str, str] = {
    "favorite": "likes",
    "reply": "replies",
    "retweet": "retweets",
    "quote": "quotes",
    "share": "shares",
    "share_via_dm": "dm_shares",
    "share_via_copy_link": "copy_link_shares",
    "click": "url_clicks",
    "profile_click": "profile_visits",
    "photo_expand": "media_views",
    "vqv": "video_quality_views",
    "follow_author": "new_follows",
    "dwell_time": "dwell_seconds",
}
LARGE_DRIFT_LOG_FACTOR = 3.0


@dataclass
class SignalDrift:
    signal: str
    predicted: float
    actual: float

    @property
    def ratio(self) -> float | None:
        if self.predicted == 0:
            return None
        return self.actual / self.predicted

    @property
    def is_large(self) -> bool:
        ratio = self.ratio
        if ratio is None:
            return self.actual > 0
        return ratio >= LARGE_DRIFT_LOG_FACTOR or ratio <= (1 / LARGE_DRIFT_LOG_FACTOR)

    def to_dict(self) -> dict:
        return {
            "signal": self.signal,
            "predicted": self.predicted,
            "actual": self.actual,
            "ratio": self.ratio,
            "large_drift": self.is_large,
        }


@dataclass
class Measurement:
    post_id: str
    recorded_at: float
    drifts: list[SignalDrift] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict:
        return {
            "post_id": self.post_id,
            "recorded_at": self.recorded_at,
            "drifts": [drift.to_dict() for drift in self.drifts],
            "notes": self.notes,
        }


def compare(
    predictions: dict[str, float],
    actuals: dict[str, float],
    signal_map: dict[str, str] = SIGNAL_MAP,
) -> list[SignalDrift]:
    drifts: list[SignalDrift] = []
    for pred_key, actual_key in signal_map.items():
        if pred_key not in predictions and actual_key not in actuals:
            continue
        drifts.append(
            SignalDrift(
                signal=pred_key,
                predicted=float(predictions.get(pred_key, 0.0)),
                actual=float(actuals.get(actual_key, 0.0)),
            )
        )
    return drifts


def record(
    post_id: str,
    predictions: dict[str, float],
    actuals: dict[str, float],
    log_dir: Path = DEFAULT_LOG_DIR,
    notes: str = "",
    clock: Callable[[], float] = time.time,
) -> Measurement:
    log_dir.mkdir(parents=True, exist_ok=True)
    measurement = Measurement(
        post_id=post_id,
        recorded_at=clock(),
        drifts=compare(predictions, actuals),
        notes=notes,
    )
    (log_dir / f"{post_id}.json").write_text(
        json.dumps(measurement.to_dict(), indent=2),
        encoding="utf-8",
    )
    return measurement


def load_all(log_dir: Path = DEFAULT_LOG_DIR) -> list[Measurement]:
    if not log_dir.exists():
        return []
    measurements: list[Measurement] = []
    for path in sorted(log_dir.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        measurements.append(
            Measurement(
                post_id=data["post_id"],
                recorded_at=data["recorded_at"],
                drifts=[
                    SignalDrift(
                        signal=drift["signal"],
                        predicted=drift["predicted"],
                        actual=drift["actual"],
                    )
                    for drift in data["drifts"]
                ],
                notes=data.get("notes", ""),
            )
        )
    return measurements


def summarize(measurements: Iterable[Measurement]) -> dict:
    by_signal: dict[str, list[SignalDrift]] = {}
    for measurement in measurements:
        for drift in measurement.drifts:
            by_signal.setdefault(drift.signal, []).append(drift)

    summary: dict[str, dict] = {}
    for signal, drifts in by_signal.items():
        ratios = [drift.ratio for drift in drifts if drift.ratio is not None]
        if not ratios:
            summary[signal] = {
                "count": len(drifts),
                "avg_ratio": None,
                "median_ratio": None,
            }
            continue
        ratios_sorted = sorted(ratios)
        summary[signal] = {
            "count": len(drifts),
            "avg_ratio": sum(ratios) / len(ratios),
            "median_ratio": ratios_sorted[len(ratios_sorted) // 2],
            "over_predicting": (sum(ratios) / len(ratios)) < 1.0,
            "under_predicting": (sum(ratios) / len(ratios)) > 1.0,
        }
    return summary


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Measurement loop for x-virality predictions."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_record = sub.add_parser("record", help="Record one post's predicted-vs-actual.")
    p_record.add_argument("--post-id", required=True)
    p_record.add_argument("--predictions", type=Path, required=True)
    p_record.add_argument("--actuals", type=Path, required=True)
    p_record.add_argument("--notes", default="")
    p_record.add_argument("--log-dir", type=Path, default=DEFAULT_LOG_DIR)

    p_summary = sub.add_parser("summary", help="Aggregate across recorded posts.")
    p_summary.add_argument("--log-dir", type=Path, default=DEFAULT_LOG_DIR)
    p_summary.add_argument("--json", dest="emit_json", action="store_true")

    args = parser.parse_args(argv)
    if args.cmd == "record":
        measurement = record(
            post_id=args.post_id,
            predictions=_load_json(args.predictions),
            actuals=_load_json(args.actuals),
            log_dir=args.log_dir,
            notes=args.notes,
        )
        print(json.dumps(measurement.to_dict(), indent=2))
        return 0

    measurements = load_all(args.log_dir)
    summary = summarize(measurements)
    if args.emit_json:
        print(json.dumps({"posts": len(measurements), "by_signal": summary}, indent=2))
        return 0
    print(f"Measurements: {len(measurements)} post(s) recorded.")
    print()
    for signal, stats in sorted(summary.items()):
        label = ""
        if stats.get("over_predicting"):
            label = "  (over-predicting)"
        elif stats.get("under_predicting"):
            label = "  (under-predicting)"
        print(
            f"  {signal:<20} n={stats['count']:<3} "
            f"avg_ratio={stats['avg_ratio']}{label}"
        )
    return 0


def console_main() -> int:
    """CLI entry point for setuptools scripts."""
    return main(sys.argv[1:])


if __name__ == "__main__":
    raise SystemExit(console_main())
