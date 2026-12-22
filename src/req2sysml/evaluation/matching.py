"""Matching rules between generated artefacts and reference annotations.

Requirement matching (predicted -> reference), one-to-one:
  1. identifier match after normalisation (case, '-', '_', ' ' and leading zeros ignored);
  2. remaining requirements: greedy assignment by text similarity >= REQ_TEXT_THRESHOLD
     (max of normalised SequenceMatcher ratio and token-containment score).

Component matching (model element -> reference component):
  candidate names are the satisfying element's name, its part-definition type names and,
  if those do not match, its owning path segments (leaf first). Names are split into
  lower-case tokens (camelCase and separators), plural 's' stripped. A candidate matches an
  alias with score 1.0 (equal token sequences), 0.9 (all alias tokens contained in the
  candidate) or the token Jaccard index; the best component with score >=
  COMPONENT_THRESHOLD wins. Everything else is "unmapped" and counts as incorrect.
"""

from __future__ import annotations

import difflib
import re
from collections.abc import Iterable

from .dataset import RefComponent, RefRequirement

REQ_TEXT_THRESHOLD = 0.55
COMPONENT_THRESHOLD = 0.6
_STOP = {"the", "a", "an", "of", "and", "for", "def", "usage", "part", "system"}
# Head-noun synonym classes (finalised on the DEV split before the held-out run).
_SYNONYMS = {"analyser": "sensor", "analyzer": "sensor", "monitor": "sensor", "detector": "sensor",
             "probe": "sensor", "control": "controller", "ecu": "controller", "application": "app"}


def normalize_id(rid: str) -> str:
    s = re.sub(r"[\s_\-]", "", rid.lower())
    return re.sub(r"(?<![0-9.])0+(?=\d)", "", s)


def tokens(name: str) -> list[str]:
    name = name.split("::")[-1]
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    name = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", name)
    toks = [t for t in re.split(r"[^A-Za-z0-9]+", name.lower()) if t]
    out = []
    for t in toks:
        if len(t) > 3 and t.endswith("s") and not t.endswith("ss"):
            t = t[:-1]
        t = _SYNONYMS.get(t, t)
        if t not in _STOP:
            out.append(t)
    return out


def _text_norm(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", s.lower())).strip()


def text_similarity(a: str, b: str) -> float:
    na, nb = _text_norm(a), _text_norm(b)
    if not na or not nb:
        return 0.0
    ratio = difflib.SequenceMatcher(None, na, nb).ratio()
    ta, tb = set(na.split()), set(nb.split())
    contain = len(ta & tb) / max(1, min(len(ta), len(tb)))
    return max(ratio, 0.9 * contain if min(len(ta), len(tb)) >= 5 else 0.0)


def match_requirements(pred: list[tuple[str, str]], ref: list[RefRequirement]) -> dict[str, str]:
    """Map predicted (id, text) to reference IDs. Returns {pred_id: ref_id}."""
    mapping: dict[str, str] = {}
    ref_by_norm = {normalize_id(r.id): r.id for r in ref}
    used: set[str] = set()
    for pid, _ in pred:
        rid = ref_by_norm.get(normalize_id(pid))
        if rid and rid not in used and pid not in mapping:
            mapping[pid] = rid
            used.add(rid)
    scores = []
    for pid, ptext in pred:
        if pid in mapping:
            continue
        for r in ref:
            if r.id in used:
                continue
            s = text_similarity(ptext, r.text)
            if s >= REQ_TEXT_THRESHOLD:
                scores.append((s, pid, r.id))
    for _score, pid, rid in sorted(scores, reverse=True):
        if pid in mapping or rid in used:
            continue
        mapping[pid] = rid
        used.add(rid)
    return mapping


def _alias_score(cand: list[str], alias: list[str]) -> float:
    if not cand or not alias:
        return 0.0
    if cand == alias:
        return 1.0
    if all(t in cand for t in alias):
        return 0.9
    a, b = set(cand), set(alias)
    return len(a & b) / len(a | b)


def match_components(candidates: Iterable[str], components: list[RefComponent]) -> tuple[list[str], float]:
    """Best-matching reference component(s). Several keys are returned only when the best alias is
    *shared* (identical alias listed under several components, e.g. a combined "environment sensor
    unit"); coincidental equal scores of different aliases keep the first match, as before.
    Empty if below threshold."""
    best_keys: list[str] = []
    best, best_alias = 0.0, None
    for cand in candidates:
        ct = tokens(cand)
        for comp in components:
            for alias in [comp.key.replace("_", " "), *comp.aliases]:
                at = tokens(alias)
                score = _alias_score(ct, at)
                if score > best:
                    best, best_alias, best_keys = score, at, [comp.key]
                elif score == best and score > 0 and at == best_alias and comp.key not in best_keys:
                    best_keys.append(comp.key)
        if best >= COMPONENT_THRESHOLD:
            return best_keys, best
    return (best_keys, best) if best >= COMPONENT_THRESHOLD else ([], best)


def match_component(candidates: Iterable[str], components: list[RefComponent]) -> tuple[str | None, float]:
    keys, score = match_components(candidates, components)
    return (keys[0] if keys else None), score


def satisfier_candidates(qualified_name: str, types: list[str]) -> list[list[str]]:
    """Candidate name groups, tried in order (leaf + its types first, then parents).

    Parents exclude the package and the system of interest (``Pkg::System::...``): a link to a
    part nested inside a component is credited to that component, never to the whole system.
    """
    parts = qualified_name.split("::")
    leaf = parts[-1]
    groups = [[leaf, *[t.split("::")[-1] for t in types]]]
    for parent in reversed(parts[2:-1]):
        groups.append([parent])
    return groups


def map_satisfier_all(qualified_name: str, types: list[str], components: list[RefComponent]) -> list[str]:
    """Reference components a satisfying element maps to (several only on a tied shared alias)."""
    for group in satisfier_candidates(qualified_name, types):
        keys, _ = match_components(group, components)
        if keys:
            return keys
    return []


def map_satisfier(qualified_name: str, types: list[str], components: list[RefComponent]) -> str | None:
    keys = map_satisfier_all(qualified_name, types, components)
    return keys[0] if keys else None
