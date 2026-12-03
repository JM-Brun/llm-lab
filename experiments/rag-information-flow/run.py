"""Trace the information-flow boundaries in a deliberately transparent RAG toy system.

This is a deterministic pipeline/state-transition experiment, not an LLM benchmark.
The final consumer is a tiny rule-based extractor so that "exploitation" is
observable without pretending that a real language model was executed.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import TypedDict


@dataclass(frozen=True)
class Document:
    document_id: str
    text: str


class TraceEvent(TypedDict):
    stage: str
    details: dict[str, object]


class ScenarioResult(TypedDict):
    scenario: str
    stored: bool
    indexed: bool
    retrieved_document_ids: list[str]
    transmitted_context: str
    answer: str
    answer_source: str
    trace: list[TraceEvent]


TOKEN_PATTERN = re.compile(r"[a-z0-9]+")
FACT_PATTERN = re.compile(r"retention period is (\d+) days", re.IGNORECASE)
DOCUMENT = Document(
    document_id="orbit-policy",
    text="Project ORBIT retention period is 17 days.",
)
QUERY = "What is the ORBIT retention period?"


def tokenize(text: str) -> set[str]:
    """Return a simple, deterministic lowercase lexical token set."""
    return set(TOKEN_PATTERN.findall(text.casefold()))


def build_index(documents: list[Document]) -> dict[str, set[str]]:
    """Build a transparent inverted index from document tokens to IDs."""
    index: dict[str, set[str]] = {}
    for document in documents:
        for token in tokenize(document.text):
            index.setdefault(token, set()).add(document.document_id)
    return index


def retrieve(
    query: str, index: dict[str, set[str]], documents: list[Document], top_k: int = 1
) -> list[Document]:
    """Rank documents by lexical overlap; ties are broken by document ID."""
    if isinstance(top_k, bool) or not isinstance(top_k, int) or top_k < 1:
        raise ValueError("top_k must be a positive integer")
    scores: dict[str, int] = {}
    for token in tokenize(query):
        for document_id in index.get(token, set()):
            scores[document_id] = scores.get(document_id, 0) + 1
    by_id = {document.document_id: document for document in documents}
    ranked_ids = sorted(scores, key=lambda item: (-scores[item], item))
    return [by_id[document_id] for document_id in ranked_ids[:top_k]]


def consume_context(context: str, *, use_context: bool) -> tuple[str, str]:
    """Use a transparent rule-based reader; this function is not an LLM."""
    if not use_context or not context:
        return "unknown", "no_context_used"
    match = FACT_PATTERN.search(context)
    if match is None:
        return "unknown", "context_insufficient"
    return f"{match.group(1)} days", "retrieved_context"


def run_scenario(
    scenario: str,
    *,
    store_document: bool,
    index_documents: bool,
    query: str = QUERY,
    transmit: bool = True,
    use_context: bool = True,
) -> ScenarioResult:
    """Execute one controlled pipeline path and preserve a stage-by-stage trace."""
    trace: list[TraceEvent] = [
        {"stage": "available", "details": {"document_ids": [DOCUMENT.document_id]}}
    ]

    stored_documents = [DOCUMENT] if store_document else []
    trace.append(
        {
            "stage": "stored",
            "details": {
                "document_ids": [doc.document_id for doc in stored_documents],
                "stored": bool(stored_documents),
            },
        }
    )

    index = build_index(stored_documents) if index_documents else {}
    indexed = bool(index)
    trace.append(
        {
            "stage": "indexed",
            "details": {
                "token_count": len(index),
                "indexed_document_ids": sorted(
                    {doc_id for ids in index.values() for doc_id in ids}
                ),
            },
        }
    )

    retrieved = retrieve(query, index, stored_documents) if index else []
    trace.append(
        {
            "stage": "retrieved",
            "details": {"document_ids": [doc.document_id for doc in retrieved]},
        }
    )

    context = "\n".join(doc.text for doc in retrieved) if transmit else ""
    trace.append(
        {
            "stage": "transmitted",
            "details": {
                "context_present": bool(context),
                "character_count": len(context),
            },
        }
    )

    answer, answer_source = consume_context(context, use_context=use_context)
    exploited = answer_source == "retrieved_context"
    trace.append(
        {
            "stage": "exploited",
            "details": {
                "context_used": exploited,
                "answer": answer,
                "answer_source": answer_source,
            },
        }
    )

    return {
        "scenario": scenario,
        "stored": bool(stored_documents),
        "indexed": indexed,
        "retrieved_document_ids": [doc.document_id for doc in retrieved],
        "transmitted_context": context,
        "answer": answer,
        "answer_source": answer_source,
        "trace": trace,
    }


def run_experiment() -> dict[str, object]:
    """Run six controls isolating storage, indexing, retrieval, transmission and use."""
    scenarios = [
        run_scenario(
            "available_only",
            store_document=False,
            index_documents=False,
        ),
        run_scenario(
            "stored_not_indexed",
            store_document=True,
            index_documents=False,
        ),
        run_scenario(
            "indexed_but_query_misses",
            store_document=True,
            index_documents=True,
            query="Which color?",
        ),
        run_scenario(
            "retrieved_not_transmitted",
            store_document=True,
            index_documents=True,
            transmit=False,
        ),
        run_scenario(
            "transmitted_but_not_used",
            store_document=True,
            index_documents=True,
            use_context=False,
        ),
        run_scenario(
            "transmitted_and_used",
            store_document=True,
            index_documents=True,
        ),
    ]
    return {
        "experiment_id": "EXP-05",
        "title": "RAG information-flow boundaries",
        "system_under_test": (
            "deterministic lexical retrieval plus a rule-based context reader; not an LLM"
        ),
        "query": QUERY,
        "source_document": {
            "document_id": DOCUMENT.document_id,
            "text": DOCUMENT.text,
            "synthetic": True,
        },
        "retrieval": {
            "method": "case-folded token overlap",
            "ranking": "descending overlap count, then document ID",
            "top_k": 1,
        },
        "scenarios": scenarios,
        "interpretation": [
            "Availability and storage do not imply indexing or retrieval.",
            "Indexing and retrieval do not imply transmission to the model context.",
            "Transmission makes content available to a consumer but does not guarantee use.",
            "The rule-based reader makes exploitation observable; "
            "it is not evidence about LLM behavior.",
        ],
        "limitations": [
            "One synthetic document and one synthetic fact are used.",
            "Lexical overlap is not semantic retrieval and does not model embeddings or reranking.",
            "The context consumer is a transparent rule-based extractor, not a language model.",
            "No factuality, answer quality, calibration, robustness, or "
            "generalization claim is evaluated.",
            "The experiment traces system stages; it does not train or update model parameters.",
        ],
    }


def main() -> None:
    report = run_experiment()
    report_path = Path(__file__).resolve().parents[2] / "reports/rag-information-flow.json"
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))  # noqa: T201 - reproducible CLI output


if __name__ == "__main__":
    main()
