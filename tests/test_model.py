from src.model import predict_anomaly

def test_anomaly_detected():
    assert predict_anomaly(95, 80) is  True

def test_no_anomaly():
    assert predict_anomaly(70, 80) is  False

def test_threshold_boundary():
    assert predict_anomaly(80, 80) is  False  # exactly at threshold = not anomalous
