"""Regression tests for the canonical bilingual linguistic example."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]

FRENCH_EXAMPLE_FRAGMENTS = {
    "llm-overview": (
        "Le chat a poursuivi le chien parce qu'il était rapide",
        "Le pronom “il” peut renvoyer au chat ou au chien",
    ),
    "generation": (
        "Otis a déplacé le pupitre près du rouleau parce qu\u2019il gênait le passage",
        "Le pronom “il” peut renvoyer au pupitre ou au rouleau",
    ),
    "text-data": (
        "Le chat a poursuivi le chien parce qu'il était rapide",
        "Le tokenizer ne tranche pas cette question",
    ),
    "embedding-space": (
        "Le chat a poursuivi le chien parce qu'il était rapide",
        "le chat poursuit le chat",
    ),
    "positional-encoding": (
        "Le chat a poursuivi le chien parce qu'il était rapide",
        "positions des tokens qui encodent",
    ),
    "contextualized-representations": (
        "Otis a déplacé le pupitre près du rouleau parce qu\u2019il gênait le passage",
        "au prédicat « gênait le passage »",
    ),
    "vraisemblance": (
        "Le chat a poursuivi le chien parce qu'il était rapide",
        "Le pronom il",
    ),
    "loss": (
        "Le chat a poursuivi le chien parce qu'il était rapide",
        "Le pronom il",
    ),
    "exercises/contextualized-representations": (
        "Otis a déplacé le pupitre près du rouleau parce qu\u2019il gênait le passage",
        "Le prédicat « gênait le passage »",
    ),
    "exercises/queries-keys-values": (
        "Otis a déplacé le pupitre près du rouleau parce qu\u2019il gênait le passage",
        "La tête garantit-elle",
    ),
    "exercises/causal-masking": (
        "Otis a déplacé le pupitre près du rouleau parce qu\u2019il gênait le passage",
        "gênait le passage",
    ),
    "revision-causal-masking": (
        "Otis a déplacé le pupitre près du rouleau parce qu\u2019il gênait le passage",
        "gênait le passage",
    ),
    "revision-contextualized-representations": (
        "Otis a déplacé le pupitre près du rouleau parce qu\u2019il gênait le passage",
        "gênait le passage",
    ),
    "advent-calendar-story-day-06": (
        "Le chat a poursuivi le chien parce qu'il était rapide",
        "La représentation positionnelle",
    ),
    "advent-calendar-story-day-19": (
        "Le chat a poursuivi le chien parce qu'il était rapide",
        "token « Le »",
    ),
    "gpt-generation-walkthrough": (
        "Otis a déplacé le pupitre près du rouleau parce qu\u2019il gênait le passage",
        "ne reçoit que des IDs",
    ),
    "transformer-block-walkthrough": (
        "Le chat a poursuivi le chien parce qu'il était rapide",
        "étiquette symbolique",
    ),
}

ENGLISH_EXAMPLE_FRAGMENTS = {
    "llm-overview": (
        "The cat chased the dog because it was fast.",
        "The pronoun",
        "can refer to either the cat or the dog.",
    ),
    "generation": (
        "Otis moved the lectern beside the scroll because it was blocking the passage.",
        "The pronoun",
        "can refer to either the lectern or the scroll.",
    ),
    "text-data": (
        "The cat chased the dog because it was fast",
        "The tokenizer does not settle that question",
    ),
    "embedding-space": (
        "The cat chased the dog because it was fast",
        "does not identify either “cat” or “dog” as the antecedent",
    ),
    "positional-encoding": (
        "The cat chased the dog because it was fast",
        "positions of the tokens encoding",
    ),
    "contextualized-representations": (
        "Otis moved the lectern beside the scroll because it was blocking the passage",
        "predicate “was blocking the passage”",
    ),
    "likelihood": (
        "The cat chased the dog because it was fast",
        "The pronoun it",
    ),
    "loss": (
        "The cat chased the dog because it was fast",
        "The pronoun it",
    ),
    "exercises/contextualized-representations": (
        "Otis moved the lectern beside the scroll because it was blocking the passage",
        "predicate “was blocking the passage”",
    ),
    "exercises/queries-keys-values": (
        "Otis moved the lectern beside the scroll because it was blocking the passage",
        "Does the head guarantee",
    ),
    "exercises/causal-masking": (
        "Otis moved the lectern beside the scroll because it was blocking the passage",
        "was blocking the passage",
    ),
    "revision-causal-masking": (
        "Otis moved the lectern beside the scroll because it was blocking the passage",
        "was blocking the passage",
    ),
    "revision-contextualized-representations": (
        "Otis moved the lectern beside the scroll because it was blocking the passage",
        "predicate “was blocking the passage”",
    ),
    "advent-calendar-story-day-06": (
        "The cat chased the dog because it was fast",
        "Positional representation makes this order",
    ),
    "advent-calendar-story-day-19": (
        "The cat chased the dog because it was fast",
        "target token “The”",
    ),
    "gpt-generation-walkthrough": (
        "Otis moved the lectern beside the scroll because it was blocking the passage",
        "receives only IDs",
    ),
    "transformer-block-walkthrough": (
        "The cat chased the dog because it was fast",
        "symbolic label telling it which noun is the antecedent",
    ),
}


def test_generation_candidate_probabilities_form_a_distribution() -> None:
    source = (ROOT / "site" / "fr" / "generation.qmd").read_text(encoding="utf-8")
    source = source.replace("\u00a0", " ")
    assert "« pronom » 0,5 · « pupitre » 0,3 · « rouleau » 0,2" in source
    assert "« pronom » 0,6 · « chat » 0,2 · « chien » 0,2" not in source


def test_vraisemblance_reuses_generation_probabilities_and_product() -> None:
    source = (ROOT / "site" / "fr" / "vraisemblance.qmd").read_text(encoding="utf-8")
    assert "$0{,}6$ à « Le »" in source
    assert "$0{,}5$ à « pronom »" in source
    assert "$0{,}8$ à « il »" in source
    assert "=0{,}6\\times0{,}5\\times0{,}8=0{,}24." in source


def test_loss_reuses_generation_probabilities_and_nll_values() -> None:
    source = (ROOT / "site" / "fr" / "loss.qmd").read_text(encoding="utf-8")
    assert "Le pronom il" in source
    assert "$0{,}6$, $0{,}5$ et $0{,}8$" in source
    assert r"\ell_2=-\ln(0{,}5)\approx0{,}693" in source
    assert r"\mathcal L=\frac{0{,}511+0{,}693+0{,}223}{3}\approx0{,}476" in source


@pytest.mark.parametrize("page_id", tuple(FRENCH_EXAMPLE_FRAGMENTS))
def test_french_pages_include_the_linguistic_case_naturally(page_id: str) -> None:
    source = (ROOT / "site" / "fr" / f"{page_id}.qmd").read_text(encoding="utf-8")
    for fragment in FRENCH_EXAMPLE_FRAGMENTS[page_id]:
        assert fragment.casefold() in source.casefold(), f"fr/{page_id} is missing {fragment!r}"


@pytest.mark.parametrize("page_id", tuple(ENGLISH_EXAMPLE_FRAGMENTS))
def test_english_pages_include_the_linguistic_case_naturally(page_id: str) -> None:
    source = (ROOT / "site" / "en" / f"{page_id}.qmd").read_text(encoding="utf-8")
    for fragment in ENGLISH_EXAMPLE_FRAGMENTS[page_id]:
        assert fragment.casefold() in source.casefold(), f"en/{page_id} is missing {fragment!r}"


@pytest.mark.parametrize(
    ("language", "probability_page"), [("fr", "probabilites"), ("en", "probabilities")]
)
def test_first_step_matches_generation(language: str, probability_page: str) -> None:
    site = ROOT / "site" / language
    generation = (site / "generation.qmd").read_text(encoding="utf-8")
    _, _, first_step = generation.partition("<span data-generation-distribution>")
    candidates = first_step.split("</span>", maxsplit=1)[0].replace("\u00a0", " ").split(" · ")

    source = (site / f"{probability_page}.qmd").read_text(encoding="utf-8")
    _, _, example = source.partition('<a id="running-example-next-token"></a>')
    data = example.split("\n## ", maxsplit=1)[0]
    rows = [
        [cell.strip() for cell in line.split("|")[1:-1]]
        for line in data.splitlines()
        if line.startswith(("| «", "| “"))
    ]

    logits_source = (site / "logits.qmd").read_text(encoding="utf-8")
    _, _, projection = logits_source.partition("{#running-example-output-projection}")
    projection = projection.split("\n## ", maxsplit=1)[0]
    projection_scores = re.findall(
        r'<th scope="row"[^>]*>([^<]+)</th><td[^>]*>[^<]+</td><td[^>]*>([^<]+)</td>', projection
    )
    assert projection_scores == [(token, score) for token, score, _, _ in rows]

    assert [f"{token} {probability}" for token, _, _, probability in rows] == candidates
    normalizer = sum(int(exponential) for _, _, exponential, _ in rows)
    assert normalizer == 10
    for _, logit, exponential, probability in rows:
        expected_logit = "$0$" if exponential == "1" else rf"$\ln {exponential}$"
        assert logit == expected_logit
        assert float(probability.replace(",", ".")) == pytest.approx(int(exponential) / normalizer)
