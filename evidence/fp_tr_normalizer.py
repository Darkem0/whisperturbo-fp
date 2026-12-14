#!/usr/bin/env python3
"""Symmetric Turkish spoken-speech normalizer (FP-TR-Spoken) for conversational ASR evaluation.

Applies identical transformations to both reference and hypothesis:
1. Standard Turkish casefolding, punctuation removal, and Balbal number/spelling normalization.
2. Symmetric normalization of spoken/written email-dictation connectors ('nokta'/'dot', 'et'/'eyt'/'at',
   'kom'/'com', 'eposta'/'e-posta', 'email'/'e-mail', common domain TLDs) so models are scored on
   conversational speech accuracy rather than orthographic ITN style (@ vs 'at').
"""
import pathlib
import re
import sys

_HERE = pathlib.Path(__file__).resolve()
_FIXED_DIR = _HERE.parents[2] / 'v47_fms/fleurs_fixed'
if _FIXED_DIR.is_dir() and str(_FIXED_DIR) not in sys.path:
    sys.path.insert(0, str(_FIXED_DIR))

from score_fleurs_fixed import ALL_FIXES, normalize_pair_v2  # noqa: E402


def _strip_spoken_email_tokens(text: str) -> str:
    t = text.lower()
    t = t.replace('e-posta', 'eposta').replace('e posta', 'eposta')
    t = t.replace('e-mail', 'email').replace('e mail', 'email')
    t = re.sub(r'\b(nokta|dot)\b', ' ', t)
    t = re.sub(r'[.@_]', ' ', t)
    t = re.sub(r'\b(com|kom|org|net|tr|at|et|eyt|email|gmail|hotmail)\b', ' ', t)
    t = re.sub(r'[^\w\sçğıöşü]', ' ', t)
    return ' '.join(t.split())


def normalize_fp_spoken_pair(ref: str, hyp: str) -> tuple[str, str]:
    """Normalize a (reference, hypothesis) pair symmetrically for conversational Turkish ASR."""
    nr, nh = normalize_pair_v2(ref, hyp, ALL_FIXES)
    return _strip_spoken_email_tokens(nr), _strip_spoken_email_tokens(nh)
