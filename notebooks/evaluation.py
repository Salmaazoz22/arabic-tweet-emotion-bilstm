"""
Every model (Yassin's BiLSTM, the LSTM baseline, TF-IDF + logistic regression and the
bonus model) is scored with the same function, so all numbers in the report are comparable.

Usage:
    from evaluation import evaluate, summarize_runs, plot_confusion
    res = evaluate(y_true, y_pred, name="baseline seed 42")
    print(res["accuracy"], res["macro_f1"]); display(res["per_class"])
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import (accuracy_score, f1_score,
                             precision_recall_fscore_support, confusion_matrix)

# Fixed class order for every table and every confusion matrix (same ids as Salma's label2id)
CLASS_NAMES = ["anger", "joy", "sadness", "love", "fear"]
LABELS = list(range(len(CLASS_NAMES)))          # 0 .. 4


def to_labels(y):
    y = np.asarray(y)
    if y.ndim == 2:                              # softmax output or one-hot
        y = y.argmax(axis=1)
    return y.astype(int)


def evaluate(y_true, y_pred, name=""):
    """Score one set of predictions.

    Returns a dict with:
      accuracy, macro_f1, weighted_f1  -> single numbers
      per_class                        -> DataFrame: precision, recall, f1, support for each class
      confusion                        -> DataFrame of counts: rows = true class, columns = predicted class
    """
    y_true, y_pred = to_labels(y_true), to_labels(y_pred)
    assert len(y_true) == len(y_pred), (len(y_true), len(y_pred))

    p, r, f, s = precision_recall_fscore_support(y_true, y_pred, labels=LABELS, zero_division=0)
    per_class = pd.DataFrame({"precision": p, "recall": r, "f1": f, "support": s}, index=CLASS_NAMES)

    cm = confusion_matrix(y_true, y_pred, labels=LABELS)
    confusion = pd.DataFrame(cm, index=[f"true {c}" for c in CLASS_NAMES],
                             columns=[f"pred {c}" for c in CLASS_NAMES])

    return {
        "name": name,
        "accuracy": accuracy_score(y_true, y_pred),
        # macro: plain average of the 5 per-class F1 scores (every class counts the same)
        "macro_f1": f1_score(y_true, y_pred, labels=LABELS, average="macro", zero_division=0),
        # weighted: average weighted by how many tweets each class has
        "weighted_f1": f1_score(y_true, y_pred, labels=LABELS, average="weighted", zero_division=0),
        "per_class": per_class,
        "confusion": confusion,
    }


def summarize_runs(results, name):
    """Mean and sample standard deviation (ddof=1, as in Yassin's summary) over several runs."""
    row = {"model": name, "runs": len(results)}
    for k in ["accuracy", "macro_f1", "weighted_f1"]:
        v = np.array([r[k] for r in results])
        row[f"{k}_mean"] = v.mean()
        row[f"{k}_std"] = v.std(ddof=1) if len(v) > 1 else 0.0
    return row


def mean_per_class(results):
    """Average the per-class table over several runs"""
    return sum(r["per_class"] for r in results) / len(results)


def plot_confusion(confusion, title, path=None, normalize=True):
    """Draw a confusion matrix"""
    cm = confusion.to_numpy().astype(float)
    shown = cm / cm.sum(axis=1, keepdims=True) * 100 if normalize else cm
    fig, ax = plt.subplots(figsize=(5.5, 4.8))
    im = ax.imshow(shown, cmap="Blues")
    ax.set_xticks(LABELS, CLASS_NAMES); ax.set_yticks(LABELS, CLASS_NAMES)
    ax.set_xlabel("predicted class"); ax.set_ylabel("true class"); ax.set_title(title)
    for i in LABELS:
        for j in LABELS:
            text = f"{shown[i, j]:.1f}%\n({int(cm[i, j])})" if normalize else f"{int(cm[i, j])}"
            ax.text(j, i, text, ha="center", va="center", fontsize=8,
                    color="white" if shown[i, j] > shown.max() / 2 else "black")
    fig.colorbar(im, ax=ax, fraction=0.046)
    plt.tight_layout()
    if path:
        plt.savefig(path, dpi=200)
    plt.show()
