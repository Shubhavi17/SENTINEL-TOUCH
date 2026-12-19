"""Confusion matrix and the metrics used in the paper (Eq. 10-11)."""
import numpy as np


def confusion(y, pred):
    y, pred = np.asarray(y).astype(bool), np.asarray(pred).astype(bool)
    return {"TP": int((pred & y).sum()), "TN": int((~pred & ~y).sum()),
            "FP": int((pred & ~y).sum()), "FN": int((~pred & y).sum())}


def _div(a, b):
    return a / b if b else 0.0


def metrics(y, pred):
    c = confusion(y, pred)
    precision = _div(c["TP"], c["TP"] + c["FP"])
    recall = _div(c["TP"], c["TP"] + c["FN"])
    f1 = _div(2 * precision * recall, precision + recall)
    fpr = _div(c["FP"], c["FP"] + c["TN"])
    return {**c, "precision": precision, "recall": recall, "f1": f1, "fpr": fpr}
