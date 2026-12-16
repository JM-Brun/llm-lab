"""Trace where knowledge updates live and what survives a request reset.

This is a deterministic state-transition model, not an LLM, trainer, RAG
benchmark, LoRA implementation, or model-editing implementation.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Fact:
    fact_id: str
    value: str
    version: int
    source: str


@dataclass
class KnowledgeState:
    base_parameters: dict[str, Fact]
    adapter_parameters: dict[str, Fact] = field(default_factory=dict)
    external_store: dict[str, Fact] = field(default_factory=dict)
    active_context: dict[str, Fact] = field(default_factory=dict)
    checkpoint_version: int = 1
    adapter_version: int = 0
    corpus_version: int = 1
    events: list[dict[str, Any]] = field(default_factory=list)

    @classmethod
    def initial(cls) -> "KnowledgeState":
        return cls(
            base_parameters={
                "ORBIT-retention": Fact(
                    "ORBIT-retention", "17 days", 1, "base-checkpoint"
                )
            },
            external_store={
                "ORBIT-retention": Fact(
                    "ORBIT-retention", "17 days", 1, "policy-document-v1"
                )
            },
        )

    def record(self, operation: str, **details: Any) -> None:
        self.events.append({"operation": operation, **details})

    def add_icl_example(self, fact: Fact) -> None:
        self.active_context[fact.fact_id] = fact
        self.record("icl_context_added", fact=asdict(fact))

    def update_external_store(self, fact: Fact) -> None:
        self.external_store[fact.fact_id] = fact
        self.record("external_document_updated", fact=asdict(fact))

    def remove_external_record(self, fact_id: str) -> None:
        self.external_store.pop(fact_id, None)
        self.record("external_record_removed", fact_id=fact_id)

    def attach_adapter(self, fact: Fact) -> None:
        self.adapter_parameters[fact.fact_id] = fact
        self.adapter_version += 1
        self.record(
            "adapter_attached",
            adapter_version=self.adapter_version,
            fact=asdict(fact),
            implementation_note=(
                "Abstract adapter state; no LoRA matrices or neural training."
            ),
        )

    def detach_adapter(self) -> None:
        self.adapter_parameters.clear()
        self.record("adapter_detached")

    def edit_parameters(self, fact: Fact) -> None:
        self.base_parameters[fact.fact_id] = fact
        self.checkpoint_version += 1
        self.record(
            "parameter_edit_applied",
            checkpoint_version=self.checkpoint_version,
            fact=asdict(fact),
        )

    def restore_base_checkpoint(self) -> None:
        self.base_parameters["ORBIT-retention"] = Fact(
            "ORBIT-retention", "17 days", 1, "restored-base-checkpoint"
        )
        self.checkpoint_version = 1
        self.record("base_checkpoint_restored", checkpoint_version=1)

    def continue_pretraining(self, corpus_version: int) -> None:
        self.corpus_version = corpus_version
        self.checkpoint_version += 1
        self.record(
            "continued_pretraining_checkpoint_created",
            corpus_version=corpus_version,
            checkpoint_version=self.checkpoint_version,
            fact_level_effect="not_determined_without_training_and_evaluation",
        )

    def continual_update(self, stream_version: int) -> None:
        self.corpus_version = stream_version
        self.checkpoint_version += 1
        self.record(
            "continual_learning_update",
            stream_version=stream_version,
            checkpoint_version=self.checkpoint_version,
            retention="requires_evaluation_on_previous_tasks",
            fact_level_effect="not_determined_without_training_and_evaluation",
        )

    def reset_request_context(self) -> None:
        self.active_context.clear()
        self.record("request_context_reset")

    def snapshot(self, label: str) -> dict[str, Any]:
        return {
            "label": label,
            "checkpoint_version": self.checkpoint_version,
            "adapter_version": self.adapter_version,
            "corpus_version": self.corpus_version,
            "base_parameter_facts": {
                key: asdict(value) for key, value in sorted(self.base_parameters.items())
            },
            "adapter_facts": {
                key: asdict(value)
                for key, value in sorted(self.adapter_parameters.items())
            },
            "external_records": {
                key: asdict(value) for key, value in sorted(self.external_store.items())
            },
            "active_context_facts": {
                key: asdict(value) for key, value in sorted(self.active_context.items())
            },
            "events": list(self.events),
        }


def run_experiment() -> dict[str, Any]:
    """Run isolated update-surface scenarios against one synthetic fact."""
    updated = Fact("ORBIT-retention", "23 days", 2, "synthetic-update-v2")
    scenarios: list[dict[str, Any]] = []

    state = KnowledgeState.initial()
    state.add_icl_example(updated)
    scenarios.append(
        {
            "method": "in_context_learning",
            "before_reset": state.snapshot("updated context"),
            "after_reset": (
                state.reset_request_context(),
                state.snapshot("request context cleared"),
            )[1],
            "persistence": "request-scoped",
            "withdrawal": "clear the context or remove the demonstration",
        }
    )

    state = KnowledgeState.initial()
    state.update_external_store(
        Fact(updated.fact_id, updated.value, updated.version, "policy-document-v2")
    )
    scenarios.append(
        {
            "method": "retrieval_augmented_generation",
            "after_source_update": state.snapshot("external source updated"),
            "after_source_withdrawal": (
                state.remove_external_record(updated.fact_id),
                state.snapshot("external record removed"),
            )[1],
            "persistence": "external-store-scoped; available only if retrieved",
            "withdrawal": "remove or supersede the source and refresh the index",
        }
    )

    state = KnowledgeState.initial()
    state.attach_adapter(
        Fact(updated.fact_id, updated.value, updated.version, "adapter-training-data")
    )
    scenarios.append(
        {
            "method": "sft_with_parameter_efficient_adapter",
            "with_adapter": state.snapshot("adapter attached"),
            "after_adapter_detachment": (
                state.detach_adapter(),
                state.snapshot("adapter detached"),
            )[1],
            "persistence": "adapter-checkpoint-scoped",
            "withdrawal": "detach the adapter or restore its previous version",
        }
    )

    state = KnowledgeState.initial()
    state.edit_parameters(
        Fact(updated.fact_id, updated.value, updated.version, "targeted-edit")
    )
    scenarios.append(
        {
            "method": "targeted_model_edit",
            "after_edit": state.snapshot("parameter edit applied"),
            "after_checkpoint_restore": (
                state.restore_base_checkpoint(),
                state.snapshot("base checkpoint restored"),
            )[1],
            "persistence": "edited-checkpoint-scoped",
            "withdrawal": "restore a prior checkpoint; inverse edits need their own validation",
        }
    )

    state = KnowledgeState.initial()
    state.continue_pretraining(corpus_version=2)
    scenarios.append(
        {
            "method": "continued_pretraining",
            "after_training_run_placeholder": state.snapshot(
                "new checkpoint and corpus version recorded"
            ),
            "persistence": "checkpoint-scoped",
            "withdrawal": "restore a prior checkpoint",
            "fact_level_claim": (
                "The simulator does not infer that a corpus update taught the model "
                "this specific fact."
            ),
        }
    )

    state = KnowledgeState.initial()
    state.continual_update(stream_version=2)
    scenarios.append(
        {
            "method": "continual_learning",
            "after_update_placeholder": state.snapshot(
                "successive update and checkpoint recorded"
            ),
            "persistence": "depends on the updated model, adapter, or memory design",
            "withdrawal": "version rollback; preservation of old capabilities requires evaluation",
            "fact_level_claim": (
                "Continual learning is a temporal strategy, not one parameter-update "
                "algorithm; no acquisition or retention score is simulated."
            ),
        }
    )

    return {
        "experiment_id": "EXP-06",
        "title": "Knowledge update surfaces and persistence",
        "system_under_test": "deterministic state-transition simulator; not an LLM",
        "synthetic_fact": {
            "fact_id": "ORBIT-retention",
            "old_value": "17 days",
            "new_value": "23 days",
        },
        "scenarios": scenarios,
        "interpretation": [
            "ICL changes request context, not persistent model or external state.",
            "RAG changes external records; the model sees them only when retrieved and transmitted.",
            "An adapter is a separately attachable parameter artifact in this abstraction.",
            "A model edit changes the represented checkpoint state and can be rolled back by restoring a prior checkpoint.",
            "Continued pretraining and continual learning cannot be reduced to deterministic fact insertion.",
            "Persistence and reversibility are structural properties; they do not establish answer quality.",
        ],
        "not_simulated": [
            "Neural network forward passes, gradients, optimizer updates or token losses.",
            "Actual LoRA matrices, SFT, continued pretraining, model editing or continual-learning algorithms.",
            "Retrieval ranking, context attention, answer generation or factual correctness.",
            "Generalization, catastrophic forgetting, edit locality, calibration or uncertainty.",
        ],
        "limitations": [
            "One synthetic fact and one update are represented.",
            "The state model is a teaching abstraction, not a faithful implementation of any LLM.",
            "Rollback is modeled as restoring a prior checkpoint; real edit reversibility is method-dependent.",
            "No model is trained, evaluated or benchmarked.",
        ],
    }


def main() -> None:
    report = run_experiment()
    output = Path(__file__).resolve().parents[2] / "reports/knowledge-update-surfaces.json"
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))  # noqa: T201 - reproducible CLI output


if __name__ == "__main__":
    main()
