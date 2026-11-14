"""Four-phase AST compilation and masking pipeline."""

from __future__ import annotations

from anonix.pipeline.kanon import KAnonReport, enforce_k_anonymity
from anonix.pipeline.phase0_scope import ScopeDecision, ScopePlan, evaluate_scopes
from anonix.pipeline.phase1_index import (
    CoverageIndex,
    RuleIndex,
    UnmatchedIndex,
    build_index,
)
from anonix.pipeline.phase2_conflict import (
    ConflictLog,
    DecisionIndex,
    resolve_conflicts,
    score_selector,
)
from anonix.pipeline.phase3_apply import CoverageLog, ExecutionMode, apply_masking
from anonix.pipeline.runner import PipelineResult, run_pipeline

__all__ = [
    "ConflictLog",
    "CoverageIndex",
    "CoverageLog",
    "DecisionIndex",
    "ExecutionMode",
    "KAnonReport",
    "PipelineResult",
    "RuleIndex",
    "ScopeDecision",
    "ScopePlan",
    "UnmatchedIndex",
    "apply_masking",
    "build_index",
    "enforce_k_anonymity",
    "evaluate_scopes",
    "resolve_conflicts",
    "run_pipeline",
    "score_selector",
]
