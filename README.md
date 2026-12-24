# Datalier examples

Runnable notebooks for the [Datalier](https://github.com/The-Concave-AI/datalier-python) Python SDK, from Concave AI. Each one uses real SDK calls on small, licence-safe data, and is saved with the outputs from a real run so you can read it before you run it.

Datalier is a data platform for AI and machine learning teams: import, clean, label, version, govern and monitor data across text, images, audio, video and LiDAR.

## Set up

1. Install the SDK and the notebook dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Create an API key in the Datalier web app and put it in your environment (never in a notebook):

   ```bash
   cp .env.example .env     # then edit .env
   export DATALIER_API_KEY=...
   ```

3. Open any notebook in Jupyter, or use the Colab links below (add the key under Colab **Secrets** as `DATALIER_API_KEY`).

## What costs credits

Anything that only reads, previews or edits data is free. AI labelling is billed per item. Every notebook uses about five items per paid step, and prints an estimate before it spends anything. Running all 18 notebooks uses about 48 credits (1 credit is $0.05).

## The notebooks

| Notebook | What it shows | Credits | Colab |
|---|---|---|---|
| [00_quickstart](getting-started/00_quickstart.ipynb) | Upload, prepare, label, version and export in one pass | 5 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/getting-started/00_quickstart.ipynb) |
| [01_import_from_huggingface](curation/01_import_from_huggingface.ipynb) | Import a public dataset and see where it came from | 0 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/curation/01_import_from_huggingface.ipynb) |
| [02_clean_and_deduplicate](curation/02_clean_and_deduplicate.ipynb) | Preview, apply and undo cleaning; find personal data | 0 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/curation/02_clean_and_deduplicate.ipynb) |
| [03_label_images_with_ai](curation/03_label_images_with_ai.ipynb) | Label images with AI and review what it is unsure about | 5 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/curation/03_label_images_with_ai.ipynb) |
| [04_lidar_point_cloud_labelling](multimodal/04_lidar_point_cloud_labelling.ipynb) | Point clouds and 3D boxes from photos | 2 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/multimodal/04_lidar_point_cloud_labelling.ipynb) |
| [05_video_labelling](multimodal/05_video_labelling.ipynb) | Find scene changes in video | 10 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/multimodal/05_video_labelling.ipynb) |
| [06_audio_transcription_labelling](multimodal/06_audio_transcription_labelling.ipynb) | Transcribe speech and score it against human transcripts | 1 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/multimodal/06_audio_transcription_labelling.ipynb) |
| [07_text_classification_and_preference_ranking](multimodal/07_text_classification_and_preference_ranking.ipynb) | Classify text and rank pairs of answers | 8 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/multimodal/07_text_classification_and_preference_ranking.ipynb) |
| [08_snapshot_diff_rollback](versions/08_snapshot_diff_rollback.ipynb) | Snapshot, compare, verify and roll back | 0 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/versions/08_snapshot_diff_rollback.ipynb) |
| [09_trace_and_reproduce_a_dataset](versions/09_trace_and_reproduce_a_dataset.ipynb) | Lineage report, hash chain, OpenLineage event | 0 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/versions/09_trace_and_reproduce_a_dataset.ipynb) |
| [10_export_for_training](versions/10_export_for_training.ipynb) | Export DPO, OpenAI preference, JSONL and CSV; verify them | 4 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/versions/10_export_for_training.ipynb) |
| [11_pii_and_data_subject_requests](governance/11_pii_and_data_subject_requests.ipynb) | Find and erase one person's rows with an audit record | 3 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/governance/11_pii_and_data_subject_requests.ipynb) |
| [12_compliance_evidence](governance/12_compliance_evidence.ipynb) | Eligibility checklist, governance report, datasheet, audit chain | 0 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/governance/12_compliance_evidence.ipynb) |
| [13_exports_under_a_release_policy](governance/13_exports_under_a_release_policy.ipynb) | Release policies, warnings, exceptions, what a key cannot decide | 0 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/governance/13_exports_under_a_release_policy.ipynb) |
| [14_run_a_pipeline_end_to_end](pipelines/14_run_a_pipeline_end_to_end.ipynb) | Define, estimate and run an authorized pipeline | 4 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/pipelines/14_run_a_pipeline_end_to_end.ipynb) |
| [15_monitor_production_predictions](remediation/15_monitor_production_predictions.ipynb) | Accuracy, confusion matrix, verdict and monitors for a model | 0 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/remediation/15_monitor_production_predictions.ipynb) |
| [16_detect_and_fix_drift](remediation/16_detect_and_fix_drift.ipynb) | Diagnose a failing category and follow a correction round | 6 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/remediation/16_detect_and_fix_drift.ipynb) |
| [17_build_finetuning_data](remediation/17_build_finetuning_data.ipynb) | Turn production feedback into preference and SFT data | 0 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/The-Concave-AI/datalier-examples/blob/main/remediation/17_build_finetuning_data.ipynb) |

## What a key cannot do

API keys can read, prepare and run. They cannot do things that need a person's accountability: authorize a pipeline, issue a governance report, freeze a version, approve or deny an exception or export, close a data subject request, or change billing. The notebooks mark those steps as "a person does this in the web app" (`13_exports_under_a_release_policy` shows a key being refused).

## Safe to publish

`tools/check_notebooks.py` fails if a notebook contains an API key or token, a local path, a non-example email address, or has no saved outputs. It runs on every push.

## Licence

MIT. See [LICENSE](LICENSE). Report security problems as described in [SECURITY.md](SECURITY.md).

Topics: `mlops`, `data-labeling`, `drift-detection`, `data-versioning`, `data-lineage`, `lidar`, `computer-vision`, `fine-tuning`
