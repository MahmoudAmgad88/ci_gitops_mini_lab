def predict_anomaly(kpi_value, threshold):
    """Returns True if KPI is anomalous."""
    return kpi_value > threshold


def model_accuracy():
    """Simulates model accuracy score."""
    return 0.91
