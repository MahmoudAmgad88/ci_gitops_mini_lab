from src.model import model_accuracy

BASELINE_ACCURACY = 0.85  # minimum acceptable

accuracy = model_accuracy()
print(f"Model accuracy: {accuracy}")

if accuracy < BASELINE_ACCURACY:
    print("❌ VALIDATION FAILED — accuracy below baseline")
    exit(1)  # this makes the pipeline fail
else:
    print("✅ VALIDATION PASSED — model meets threshold")
