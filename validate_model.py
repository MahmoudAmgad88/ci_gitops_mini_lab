from src.model import model_accuracy

BASELINE_ACCURACY = 0.85

accuracy = model_accuracy()
print(f"Model accuracy: {accuracy}")

if accuracy < BASELINE_ACCURACY:
    print("VALIDATION FAILED - accuracy below baseline")
    raise SystemExit(1)
else:
    print("VALIDATION PASSED - model meets threshold")
