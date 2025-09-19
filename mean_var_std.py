import numpy as np

def mean(arr: np.ndarray):
    mean_col = np.mean(arr, axis=0)
    mean_row = np.mean(arr, axis=1)
    mean_all = np.mean(arr)
    return [mean_col.tolist(), mean_row.tolist(), float(mean_all)]

def variance(arr: np.ndarray):
    var_col = np.var(arr, axis=0)
    var_row = np.var(arr, axis=1)
    var_all = np.var(arr)
    return [var_col.tolist(), var_row.tolist(), float(var_all)]

def standard_deviation(arr: np.ndarray):
    std_col = np.std(arr, axis=0)
    std_row = np.std(arr, axis=1)
    std_all = np.std(arr)
    return [std_col.tolist(), std_row.tolist(), float(std_all)]

def max_(arr: np.ndarray):  # avoid shadowing built-in max
    max_col = np.max(arr, axis=0)
    max_row = np.max(arr, axis=1)
    max_all = np.max(arr)
    return [max_col.tolist(), max_row.tolist(), float(max_all)]

def min_(arr: np.ndarray):  # avoid shadowing built-in min
    min_col = np.min(arr, axis=0)
    min_row = np.min(arr, axis=1)
    min_all = np.min(arr)
    return [min_col.tolist(), min_row.tolist(), float(min_all)]

def Calculate(lst):
    if len(lst) != 9:
        raise ValueError("List must contain nine numbers.")
    arr = np.asarray(lst, dtype=float).reshape(3, 3)
    return {
        'mean': mean(arr),
        'variance': variance(arr),
        'standard deviation': standard_deviation(arr),
        'max': max_(arr),
        'min': min_(arr),
    }