# Model Extraction Attack on YOLOv8 (CIFAR-10)

## Overview

This project demonstrates a Model Extraction (Model Stealing) attack against a YOLOv8 image classification model trained on the CIFAR-10 dataset.

An attacker repeatedly queries a deployed victim model, collects its predictions, and trains a substitute model that approximates the victim's behavior.

The project also implements practical mitigation techniques such as Query Limiting and Label-Only APIs to reduce the effectiveness of model extraction attacks.

---

## Project Structure

```
baseline_model/
    train_baseline.py
    evaluate_baseline.py

attacker/
    query_baseline.py
    query_baseline_limited.py
    train_substitute.py
    train_substitute_limited.py

evaluation/
    victim_accuracy.py
    substitute_accuracy.py
    substitute_accuracy_limited.py
    fidelity.py
    fidelity_limited.py

mitigation/
    rate_limiting.py
    label_only_api.py

dataset/
```

---

## Attack Workflow

1. Train the victim model.
2. Query the victim model using unseen images.
3. Build a synthetic labeled dataset from victim predictions.
4. Train a substitute model on the synthetic dataset.
5. Evaluate attack success using:
   - Victim Accuracy
   - Substitute Accuracy
   - Fidelity

---

## Mitigation Techniques

### 1. Query Limiting

Restricts the number of prediction requests allowed by the API.

Effect:
- Reduces the amount of data an attacker can collect.
- Produces a lower-quality substitute model.

### 2. Label-Only API

Returns only the predicted class instead of confidence scores or probability distributions.

Effect:
- Prevents attackers from exploiting confidence values.
- Makes model extraction more difficult.

---

## Results

### Without Mitigation

| Metric | Value |
|---------|------:|
| Victim Accuracy | **80.49%** |
| Substitute Accuracy | **70.29%** |
| Fidelity | **81.04%** |
| Queries | **10,000** |

---

### With Query Limiting

| Metric | Value |
|---------|------:|
| Victim Accuracy | **80.49%** |
| Substitute Accuracy | **56.97%** |
| Fidelity | **63.49%** |
| Queries | **1,000** |

---

## Technologies

- Python
- PyTorch
- Ultralytics YOLOv8
- CIFAR-10

---

## Key Takeaway

The attack successfully reconstructs a substitute model that closely approximates the victim model.

Applying practical defenses such as query limiting and label-only APIs significantly reduces the effectiveness of the extraction attack while maintaining model functionality.