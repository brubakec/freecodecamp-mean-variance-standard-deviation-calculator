import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(list).reshape(3, 3)

    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(),
            matrix.mean(axis=1).tolist(),
            matrix.mean().item()
        ],
        'variance': [
            matrix.var(axis=0).tolist(),
            matrix.var(axis=1).tolist(),
            matrix.var().item()
        ],
        'standard deviation': [
            matrix.std(axis=0).tolist(), 
            matrix.std(axis=1).tolist(), 
            matrix.std().item()
        ],
        'max': [
            matrix.max(axis=0).tolist(), 
            matrix.max(axis=1).tolist(), 
            matrix.max().item()
        ],
        'min': [
            matrix.min(axis=0).tolist(), 
            matrix.min(axis=1).tolist(), 
            matrix.min().item()
        ],
        'sum': [
            matrix.sum(axis=0).tolist(), 
            matrix.sum(axis=1).tolist(), 
            matrix.sum().item()
        ]
    }

    return calculations


''' Key Details:

    axis=0 vs axis=1:
        In Numpy, axis=0 runs vertically down the rows (collapsing them to find column statistics),
        which maps to the project's requirement for "axis1". axis=1 runs horizontally across columns, mapping to "axis2".

    .tolist() and .item():
        Dictated by the requirement that outputs cannot be Numpy data types. .tolist() converts arrays back to standard
        Python lists, and .item() converts a single Numpy scalar into a native Python number (like float or int).
'''