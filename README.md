# Cold Storage Edge AI

![CI](https://github.com/Achyut0617/cold-storage-edge-ai/actions/workflows/ci.yml/badge.svg)

Predicts the spoilage risk of a cold-storage unit from three sensor readings and
shows it on a live dashboard. Everything runs locally on synthetic data.

| Input | Range |
|---|---|
| Temperature | -10 to 25 °C |
| Humidity | 0 to 100 % |
| Excursion duration (time outside safe range) | 0 to 240 min |

Output: one of **Normal**, **Warning** or **High Risk**, with the model's confidence,
the prediction latency, and an alert message.

## Results

A Random Forest trained on 4,800 synthetic readings and tested on 1,200 reaches
**99.75 % accuracy** and **0.995 macro-F1** (`reports/evaluation_metrics.json`).
The labels are synthetic, so these numbers show the pipeline works, not that the
model is ready for real food or pharma storage.

## Quick start

```bash
pip install -r requirements.txt
python src/generate_dataset.py      # writes data/sensor_dataset.csv
python src/train_model.py           # trains, writes models/ and reports/
streamlit run dashboard/app.py      # live dashboard
pytest -q                           # tests
```

A trained model is already in `models/`, so the dashboard and tests work straight
after install. `python src/register_model.py` prints the latest version registered
in the local MLflow store.

## Layout

```
src/generate_dataset.py   synthetic sensor data
src/train_model.py        training + evaluation (MLflow tracked)
src/inference.py          load model, validate input, predict
src/alert_engine.py       risk class -> alert message
src/sensor_simulator.py   random readings per scenario for the dashboard
dashboard/app.py          Streamlit dashboard
tests/                    pytest suite (runs in CI)
```

## Limitations

Synthetic data and labels only; not validated against real cold-chain incidents.
