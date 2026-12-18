"""Shared constants/helpers for the schema builder."""
from __future__ import annotations

import ast

GENERATED_ON = "2026-12-18"
LOW_CARD_THRESHOLD = 12
SOURCE_URL = "https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games?resource=download"
KAGGLE_API_URL = "https://www.kaggle.com/api/v1/datasets/view/piterfm/paris-2024-olympic-summer-games"


def A(type_, description, **kwargs):
    """Short helper for attribute metadata."""
    d = {"type": type_, "description": description}
    d.update(kwargs)
    return d


def parse_list_literal(raw, tolerant=True):
    """Parse a CSV cell that stores a Python-list-like literal.

    Returns (items, ok).  ``tolerant`` strips outer [] and quotes for the
    handful of malformed cells in athletes.csv.
    """
    if raw is None:
        return [], False
    text = str(raw).strip()
    if text == "" or text.lower() == "nan":
        return [], False
    try:
        value = ast.literal_eval(text)
        if isinstance(value, (list, tuple)):
            return [str(v) for v in value], True
        return [str(value)], True
    except Exception:
        if tolerant and text.startswith("[") and text.endswith("]"):
            inner = text[1:-1].strip()
            if inner == "":
                return [], True
            return [p.strip().strip("'\"") for p in inner.split(",") if p.strip()], False
        return [text.strip("'\"")], False
