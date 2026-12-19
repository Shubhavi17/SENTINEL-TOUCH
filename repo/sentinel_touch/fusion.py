"""Quality-aware weighted fusion (Eq. 8-9). PROPOSED ONLY - not evaluated in the paper."""


def fuse(z, w, v, tau, gates_ok=True):
    """z: modality scores, w: weights (>= 0), v: 1 if the modality is available and passes quality checks."""
    denom = sum(v[j] * w[j] for j in z)
    if denom <= 0:
        return "UNKNOWN"          # no valid modality: never fabricate a score
    score = sum(v[j] * w[j] * z[j] for j in z) / denom
    return "ALERT" if (score >= tau and gates_ok) else "NO-ALERT"
