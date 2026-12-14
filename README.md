# Edge AI Systems

[![CI](https://github.com/Achyut0617/edge-ai-systems/actions/workflows/ci.yml/badge.svg)](https://github.com/Achyut0617/edge-ai-systems/actions/workflows/ci.yml)

AI that runs where the data is: on a Jetson board, a local machine or a sensor
gateway, with no cloud round trip. All three were built as graded semester projects
in my B.Tech in Computer Science and Engineering (AI & Edge Computing). Each one also
has features I added myself, beyond what the semester brief asked for.

Each project is a standalone folder, merged here with its full commit history.

| Folder | Project | What runs at the edge | Stack | Original repo |
|---|---|---|---|---|
| [`clawbot-agent/`](clawbot-agent) | **ClawBot**: local voice-controlled robotic agent | Offline speech recognition, LLM task planning through OpenClaw and Ollama, a safety policy with an approval gate, local task history, spoken feedback | Python, Vosk, Ollama, OpenClaw, pyttsx3, SQLite, Typer | [clawbot_agent](https://github.com/Achyut0617/clawbot_agent) |
| [`rehab-motion-evaluator/`](rehab-motion-evaluator) | **Rehab Motion Evaluator**: real-time physiotherapy exercise monitor | Pose estimation, joint-angle scoring and rep counting on an NVIDIA Jetson Orin Nano | Python, MediaPipe, YOLOv8-Pose, TensorRT (FP16), Flask, SQLite | [rehab-motion-evaluator](https://github.com/Achyut0617/rehab-motion-evaluator) |
| [`cold-storage-edge-ai/`](cold-storage-edge-ai) | **Cold Storage Edge AI**: spoilage-risk prediction | Classifies temperature, humidity and excursion time as Normal, Warning or High Risk, with a live dashboard | Python, scikit-learn, Streamlit, Plotly, MLflow | [cold-storage-edge-ai](https://github.com/Achyut0617/cold-storage-edge-ai) |

## Continuous integration

One workflow at the repo root ([`.github/workflows/ci.yml`](.github/workflows/ci.yml))
runs each project's lint and tests from its own folder, and only for the projects a
change touches.

| Project | Checks |
|---|---|
| `clawbot-agent` | `ruff check`, `pytest` |
| `rehab-motion-evaluator` | `ruff check`, `pytest` (no GPU needed) |
| `cold-storage-edge-ai` | `pytest` |

## Run a project

```bash
cd rehab-motion-evaluator      # or clawbot-agent, cold-storage-edge-ai
```

Then follow that folder's README. Each keeps its own requirements, license,
changelog and docs.

> The rehab evaluator is a monitoring prototype, not a medical device. Its scores
> are computational indicators, not clinical assessments.
