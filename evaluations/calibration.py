import numpy as np

def expected_calibration_error(confidences, correctness, bins=5):
    confidences = np.array(confidences) / 100
    correctness = np.array(correctness)

    bin_edges = np.linspace(0, 1, bins + 1)
    ece = 0

    for i in range(bins):
        mask = (confidences >= bin_edges[i]) & (confidences < bin_edges[i+1])
        if mask.sum() == 0:
            continue
        bin_acc = correctness[mask].mean()
        bin_conf = confidences[mask].mean()
        ece += abs(bin_acc - bin_conf) * mask.mean()

    return ece
