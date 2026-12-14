import pytest

from src.alert_engine import create_alert
from src.inference import load_model, predict_risk
from src.sensor_simulator import generate_reading


@pytest.mark.parametrize("label,level", [
    ("Normal", "NORMAL"),
    ("Warning", "WARNING"),
    ("High Risk", "HIGH RISK"),
    ("something else", "UNKNOWN"),
])
def test_alert_levels(label, level):
    assert create_alert(label)["level"] == level


@pytest.mark.parametrize("scenario", ["Normal", "Warning", "High Risk", "Random"])
def test_simulated_readings_are_accepted_by_model(scenario):
    reading = generate_reading(scenario)
    result = predict_risk(load_model(), **reading)
    assert result["risk_label"] in {"Normal", "Warning", "High Risk"}


def test_unknown_scenario_is_rejected():
    with pytest.raises(ValueError):
        generate_reading("Tornado")


@pytest.mark.parametrize("temp,hum,exc", [(-11, 50, 0), (26, 50, 0), (4, 50, -1), (4, 50, 241)])
def test_out_of_range_inputs_are_rejected(temp, hum, exc):
    with pytest.raises(ValueError):
        predict_risk(load_model(), temp, hum, exc)
