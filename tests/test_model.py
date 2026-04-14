from src.model import predict_anomaly

def test_anomaly_detected():
    assert predict_anomaly(95, 80) == True

def test_no_anomaly():
    assert predict_anomaly(70, 80) == False

def test_threshold_boundary():
    assert predict_anomaly(80, 80) == False  # exactly at threshold = not anomalous