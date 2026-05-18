#!/usr/bin/env python3
"""Heuristic weighted-score simulator for X (For You) posts."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

NEGATIVE_SCORES_OFFSET = 1.0
DEFAULT_MIN_VIDEO_DURATION_MS = 5_000


@dataclass(frozen=True)
class ScoringWeights:
    favorite: float = 0.5
    reply: float = 13.5
    retweet: float = 1.0
    photo_expand: float = 0.1
    click: float = 0.1
    profile_click: float = 12.0
    vqv: float = 0.005
    share: float = 1.0
    share_via_dm: float = 1.0
    share_via_copy_link: float = 1.0
    dwell: float = 0.5
    quote: float = 1.0
    quoted_click: float = 1.0
    quoted_vqv: float = 0.005
    cont_dwell_time: float = 0.0001
    cont_click_dwell_time: float = 0.0001
    follow_author: float = 24.0
    not_interested: float = -8.0
    block_author: float = -80.0
    mute_author: float = -40.0
    report: float = -100.0
    not_dwelled: float = -0.5
    min_video_duration_ms: int = DEFAULT_MIN_VIDEO_DURATION_MS
    enable_quoted_vqv_duration_check: bool = True

    @property
    def positive_sum(self) -> float:
        return (
            self.favorite
            + self.reply
            + self.retweet
            + self.photo_expand
            + self.click
            + self.profile_click
            + self.vqv
            + self.share
            + self.share_via_dm
            + self.share_via_copy_link
            + self.dwell
            + self.quote
            + self.quoted_click
            + self.quoted_vqv
            + self.follow_author
        )

    @property
    def negative_sum(self) -> float:
        return -(
            self.not_interested
            + self.block_author
            + self.mute_author
            + self.report
            + self.not_dwelled
        )

    @property
    def total_sum(self) -> float:
        return self.positive_sum + self.negative_sum


@dataclass(frozen=True)
class PhoenixScores:
    favorite: float = 0.0
    reply: float = 0.0
    retweet: float = 0.0
    photo_expand: float = 0.0
    click: float = 0.0
    profile_click: float = 0.0
    vqv: float = 0.0
    share: float = 0.0
    share_via_dm: float = 0.0
    share_via_copy_link: float = 0.0
    dwell: float = 0.0
    quote: float = 0.0
    quoted_click: float = 0.0
    quoted_vqv: float = 0.0
    dwell_time: float = 0.0
    click_dwell_time: float = 0.0
    follow_author: float = 0.0
    not_interested: float = 0.0
    block_author: float = 0.0
    mute_author: float = 0.0
    report: float = 0.0
    not_dwelled: float = 0.0


@dataclass(frozen=True)
class Candidate:
    scores: PhoenixScores
    in_network: bool = True
    video_duration_ms: int | None = None
    quoted_video_duration_ms: int | None = None
    author_id: int = 0


def vqv_weight(candidate: Candidate, weights: ScoringWeights) -> float:
    if (
        candidate.video_duration_ms is not None
        and candidate.video_duration_ms > weights.min_video_duration_ms
    ):
        return weights.vqv
    return 0.0


def quoted_vqv_weight(candidate: Candidate, weights: ScoringWeights) -> float:
    if not weights.enable_quoted_vqv_duration_check:
        return weights.quoted_vqv
    if (
        candidate.quoted_video_duration_ms is not None
        and candidate.quoted_video_duration_ms > weights.min_video_duration_ms
    ):
        return weights.quoted_vqv
    return 0.0


def compute_weighted_score(candidate: Candidate, weights: ScoringWeights) -> float:
    scores = candidate.scores
    return (
        scores.favorite * weights.favorite
        + scores.reply * weights.reply
        + scores.retweet * weights.retweet
        + scores.photo_expand * weights.photo_expand
        + scores.click * weights.click
        + scores.profile_click * weights.profile_click
        + scores.vqv * vqv_weight(candidate, weights)
        + scores.share * weights.share
        + scores.share_via_dm * weights.share_via_dm
        + scores.share_via_copy_link * weights.share_via_copy_link
        + scores.dwell * weights.dwell
        + scores.quote * weights.quote
        + scores.quoted_click * weights.quoted_click
        + scores.quoted_vqv * quoted_vqv_weight(candidate, weights)
        + scores.dwell_time * weights.cont_dwell_time
        + scores.click_dwell_time * weights.cont_click_dwell_time
        + scores.follow_author * weights.follow_author
        + scores.not_interested * weights.not_interested
        + scores.block_author * weights.block_author
        + scores.mute_author * weights.mute_author
        + scores.report * weights.report
        + scores.not_dwelled * weights.not_dwelled
    )


def offset_score(
    combined: float,
    weights: ScoringWeights,
    negative_offset: float = NEGATIVE_SCORES_OFFSET,
) -> float:
    if weights.total_sum == 0.0:
        return max(combined, 0.0)
    if combined < 0.0:
        return (combined + weights.negative_sum) / weights.total_sum * negative_offset
    return combined + negative_offset


def diversity_multiplier(position: int, decay: float, floor: float) -> float:
    return (1.0 - floor) * (decay**position) + floor


def apply_author_diversity(
    candidates: list[Candidate],
    weighted: list[float],
    decay: float,
    floor: float,
) -> list[float]:
    indexed = sorted(enumerate(weighted), key=lambda item: item[1], reverse=True)
    author_counts: dict[int, int] = {}
    adjusted = [0.0] * len(candidates)
    for original_index, weight in indexed:
        author_id = candidates[original_index].author_id
        position = author_counts.get(author_id, 0)
        author_counts[author_id] = position + 1
        adjusted[original_index] = weight * diversity_multiplier(position, decay, floor)
    return adjusted


def apply_oon(
    candidates: list[Candidate],
    adjusted: list[float],
    oon_factor: float,
) -> list[float]:
    return [
        score * oon_factor if not candidate.in_network else score
        for candidate, score in zip(candidates, adjusted)
    ]


@dataclass(frozen=True)
class ScoreReport:
    candidate: Candidate
    combined: float
    offset: float
    diversity_adjusted: float
    final: float
    vqv_eligible: bool
    quoted_vqv_eligible: bool

    def explain(self) -> str:
        return "\n".join(
            [
                f"in_network={self.candidate.in_network}",
                f"video_duration_ms={self.candidate.video_duration_ms} "
                f"(vqv_eligible={self.vqv_eligible})",
                f"combined_weighted_score={self.combined:.4f}",
                f"offset_score={self.offset:.4f}",
                f"after_diversity={self.diversity_adjusted:.4f}",
                f"final={self.final:.4f}",
            ]
        )


def score_batch(
    candidates: Iterable[Candidate],
    weights: ScoringWeights = ScoringWeights(),
    *,
    diversity_decay: float = 0.7,
    diversity_floor: float = 0.3,
    oon_factor: float = 0.5,
) -> list[ScoreReport]:
    items = list(candidates)
    combined = [compute_weighted_score(candidate, weights) for candidate in items]
    offset = [offset_score(score, weights) for score in combined]
    diversity = apply_author_diversity(items, offset, diversity_decay, diversity_floor)
    final = apply_oon(items, diversity, oon_factor)
    return [
        ScoreReport(
            candidate=candidate,
            combined=combined[index],
            offset=offset[index],
            diversity_adjusted=diversity[index],
            final=final[index],
            vqv_eligible=vqv_weight(candidate, weights) > 0.0,
            quoted_vqv_eligible=quoted_vqv_weight(candidate, weights) > 0.0,
        )
        for index, candidate in enumerate(items)
    ]


def _candidate_from_dict(data: dict) -> Candidate:
    return Candidate(
        scores=PhoenixScores(**data.get("scores", {})),
        in_network=data.get("in_network", True),
        video_duration_ms=data.get("video_duration_ms"),
        quoted_video_duration_ms=data.get("quoted_video_duration_ms"),
        author_id=data.get("author_id", 0),
    )


def _report_to_dict(report: ScoreReport) -> dict:
    return {
        "candidate": {
            "scores": report.candidate.scores.__dict__,
            "in_network": report.candidate.in_network,
            "video_duration_ms": report.candidate.video_duration_ms,
            "quoted_video_duration_ms": report.candidate.quoted_video_duration_ms,
            "author_id": report.candidate.author_id,
        },
        "combined": report.combined,
        "offset": report.offset,
        "diversity_adjusted": report.diversity_adjusted,
        "final": report.final,
        "vqv_eligible": report.vqv_eligible,
        "quoted_vqv_eligible": report.quoted_vqv_eligible,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Score x-virality candidates from JSON input."
    )
    parser.add_argument(
        "--input",
        help="JSON file containing one candidate object or a list of candidates.",
    )
    parser.add_argument(
        "--json",
        dest="emit_json",
        action="store_true",
        help="Emit the score report(s) as JSON.",
    )
    args = parser.parse_args(argv)

    if not args.input:
        parser.print_help()
        return 0

    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    raw_candidates = payload if isinstance(payload, list) else [payload]
    reports = score_batch([_candidate_from_dict(item) for item in raw_candidates])
    if args.emit_json:
        print(json.dumps([_report_to_dict(report) for report in reports], indent=2))
        return 0

    for index, report in enumerate(reports, start=1):
        print(f"Candidate {index}")
        print(report.explain())
        print()
    return 0


def console_main() -> int:
    """CLI entry point for setuptools scripts."""
    return main(sys.argv[1:])


if __name__ == "__main__":
    raise SystemExit(console_main())


__all__ = [
    "DEFAULT_MIN_VIDEO_DURATION_MS",
    "NEGATIVE_SCORES_OFFSET",
    "Candidate",
    "PhoenixScores",
    "ScoreReport",
    "ScoringWeights",
    "apply_author_diversity",
    "apply_oon",
    "compute_weighted_score",
    "diversity_multiplier",
    "offset_score",
    "quoted_vqv_weight",
    "score_batch",
    "vqv_weight",
]
