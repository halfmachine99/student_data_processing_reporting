"""Numerical analysis with NumPy arrays."""
import numpy as np


def numpy_statistics(df):
    columns = [column for column in ("maths", "science", "english") if column in df.columns]
    if not columns or df.empty:
        return {"array": np.array([]), "message": "No data available"}
    marks = df[columns].to_numpy(dtype=float)
    return {
        "array": marks,
        "shape": marks.shape,
        "subject_mean": np.mean(marks, axis=0),
        "subject_median": np.median(marks, axis=0),
        "subject_std": np.std(marks, axis=0),
        "subject_variance": np.var(marks, axis=0),
        "percentiles": np.percentile(marks, [25, 50, 75], axis=0),
        "row_total": np.sum(marks, axis=1),
        "row_average": np.mean(marks, axis=1),
        "failing_scores": marks[marks < 35],
        "normalised": (marks - marks.min()) / (marks.max() - marks.min()) if marks.max() != marks.min() else np.zeros_like(marks),
        "curved": np.clip(marks + 5, 0, 100),
        "pass_fail": np.where(np.all(marks >= 35, axis=1), "Pass", "Fail"),
        "rank": np.argsort(-np.sum(marks, axis=1)) + 1,
    }
