import json
import matplotlib.pyplot as plt
from evaluation.calibration import expected_calibration_error

data = json.load(open("results.json"))

conf = [d["confidence"] for d in data]
corr = [d["correct"] for d in data]

ece = expected_calibration_error(conf, corr)
print("Expected Calibration Error:", round(ece, 3))

plt.scatter(conf, corr)
plt.xlabel("Confidence")
plt.ylabel("Correctness")
plt.title("Confidence vs Correctness")
plt.show()
