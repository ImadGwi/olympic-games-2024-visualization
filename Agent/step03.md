# STEP 3 — Prediction Tab, Monitoring, and Deployment

> **Audience:** a coding agent implementing Step 3 in this repository.
> **Status:** planning prompt only. Do not start implementation until the user asks to
> continue with Step 3.
> **Read first:** `Agent/PLAN.md`, `Agent/step1.md`, `Agent/step2.md`,
> `docs/ml_data_notes.md`, and the current `app.py` and `src/ml/` package.

---

## 0. Rules for the agent

1. Preserve the existing four analytics tabs, global filters, `get_data()`, and
   `filter_data()` interfaces. Add a fifth tab without changing Step 1 behavior.
2. Use the model bundle and exact feature order recorded in `docs/ml_data_notes.md`.
   Do not retrain or silently substitute another model in Step 3.
3. Treat this as a retrospective Paris 2024 classification demo. Never describe its
   output as a forecast, future medal chance, or reliable athlete assessment.
4. Do not use names, athlete codes, medal outcomes, results, rankings, or post-event
   information as prediction inputs. Do not add weight: it was excluded from training.
5. Do not call `predict_proba` output a confidence or calibrated probability. Show it
   only as a clearly labeled, uncalibrated model score, or omit it.
6. Do not log raw user inputs, athlete identifiers, or per-query predictions to W&B by
   default. Remote query logging and feedback collection require explicit user approval
   and a clear notice in the UI. The default is logging disabled.
7. Never put W&B credentials in source control or ask the user to paste credentials into
   chat. Configure provider secrets locally or in the deployment host.
8. The approved model pointer is the project-level W&B artifact alias
   `paris2024-athlete-medal-model:production` in `imad1404-esi/paris2024-ml`. Do not
   assume an organization Registry exists; its creation was blocked by the current plan.
9. Implement and review the app locally first. Do not publish a Space, make a repository
   public, or enable remote logging until the user approves the target and visibility.
10. Keep the user informed at checkpoints. Stop and report if the artifact contract,
    feature list, target semantics, or model availability differs from these notes.

---

## 1. Step 2 handoff and model limits

Step 2 completed the athlete-level classifier under the user-approved project-alias
fallback. The current production alias resolves to artifact v1, digest
`ae6f58f42b43e4a7508c9644a0473cdb`. The bundle is not committed to Git because generated
artifacts are ignored. W&B access or a local bundle is needed to load it.

Validation note: the earlier full test suite passed before the final training-only
threshold update. The updated training workflow and artifact publish completed, but the
full suite was not rerun after that update.

| Contract item | Value |
|---|---|
| Unit | One athlete row from the Paris 2024 snapshot |
| Target | `won_medal=1` for a unique athlete code with a true `is_medallist` row |
| Features, exact order | `age`, `height`, `gender`, `sport`, `country_code` |
| Excluded | Weight, name, athlete code, event results, medal fields, rankings, team outcome |
| Selected model | Random Forest pipeline, including fitted preprocessing |
| Stored operating threshold | `0.1495482638`, selected using grouped out-of-fold training predictions |
| Grouped CV AP | `0.2898 ± 0.0132` |
| Descriptive holdout AP | `0.2493`; holdout prevalence was `0.1810` |
| Holdout at stored threshold | Precision `0.1997`, recall `0.3648`, F1 `0.2581` |
| Calibration | Not established; do not show score as a real-world probability |

The holdout was examined in earlier diagnostics. These metrics are descriptive, not a
fresh blinded estimate. Logistic regression scored holdout AP `0.2706`, above the
selected forest's `0.2493`, even though the forest won the declared training grouped-CV
selection rule. The model remains modest and must not be presented as dependable.

### Required product wording

Use wording such as **“Paris 2024 dataset classification”** and **“classified as listed
medallist / not listed as medallist.”** Add a short explanation that this is an
educational retrospective classifier trained from a single completed Games snapshot.
It does not estimate future Olympic performance or an athlete's real chance of winning.

The cutoff is an operating threshold selected to balance precision and recall on
training-only out-of-fold predictions. It is not a probability threshold justified by
calibration. If the UI displays the raw score, label it **“uncalibrated model score”**
and explain that the number is not a medal chance. Do not use “confidence,” “likely,” or
percentage chance wording.

---

## 2. Scope and deliverables

Build a fifth Gradio tab that accepts a hypothetical athlete profile and runs the saved
pipeline. Add a reliable model loader, a small prediction service independent of Gradio,
optional privacy-preserving monitoring hooks, tests, and README handoff notes.

Do not add SHAP by default. The current model has global permutation importance only;
that is not a valid per-athlete explanation. A small global chart may show the existing
aggregate feature importance with a note that it is an association for this model, not a
causal explanation. Do not create a fabricated local explanation.

### Definition of done

| Deliverable | Done when |
|---|---|
| Model loader | Loads a validated local bundle or the approved W&B project artifact and caches it; a load failure does not stop Tabs 1–4. |
| Prediction service | Validates exact feature names/order, creates one-row input, returns the saved-threshold label and uncalibrated score without mutating the bundle. |
| Tab 5 | Has only the five model inputs, clear retrospective wording, useful validation messages, and works independently of global dashboard filters. |
| Privacy | Raw inputs and individual query results are not uploaded by default; any enabled remote monitoring is opt-in, disclosed, and minimized. |
| Failure handling | Missing W&B credentials, network failure, missing artifact, or invalid bundle yields a clear prediction-unavailable state while the dashboard remains usable. |
| Tests | Unit tests cover feature contract, threshold behavior, invalid values, loader failure, and that no raw query logging happens by default. |
| Documentation | README explains local setup, optional W&B secret configuration, model limitations, and the difference between local use and hosted deployment. |
| Deployment | Only complete after the user names and approves a host, visibility, secret configuration, and publish action. |

---

## 3. Questions to ask before hosted deployment or remote telemetry

Ask these together before any external deployment or enabling query uploads. Continue
independent local implementation while waiting for answers.

| ID | Question | Safe default |
|---|---|---|
| S1 | Where should the app be deployed: Hugging Face Spaces, another host, or local only? | Local-only implementation; do not publish. |
| S2 | If hosted, should the app be public or private? | Private until explicitly approved. |
| S3 | May the app send per-query inputs, outputs, and feedback to W&B? | No. Keep remote query logging disabled. |
| S4 | If monitoring is approved, what may be retained? | Aggregate counts and latency only; no raw inputs, identifiers, or individual predictions. |
| S5 | May a deployment service use a W&B API key as a secret to download the private project artifact? | Do not request or print the key; ask the user to configure it in the host secret manager. |

Existing user choices still apply: entity `imad1404-esi`, project `paris2024-ml`, and
project-level alias `production`. Verify project visibility and the service account's
read access before relying on remote download. Never make the project public to work
around a secret configuration issue.

---

## 4. Phase A — inspect the handoff and runtime

1. Read this file and the linked Step 1/2 documents completely.
2. Inspect `src/ml/publish.py`, the bundle schema in `src/ml/train.py`, the installed
   dependencies, `app.py`, and the current Gradio version.
3. Confirm that a local bundle exists at `artifacts/step2/production_model.joblib` or
   that the approved W&B artifact can be read. Do not fetch or publish any artifact
   before confirming the expected path and identity.
4. Inspect the bundle's metadata without printing athlete-level predictions. Verify:
   `model_kind`, `pipeline`, `feature_columns`, `target`, `threshold`, and version data.
5. Confirm the saved feature order equals exactly
   `['age', 'height', 'gender', 'sport', 'country_code']` and threshold equals the value
   recorded in section 1. If not, stop and report the mismatch.
6. Record the runtime's actual source for the model (local path or artifact URI) in
   `docs/ml_data_notes.md` after implementation.

### Loader requirements

- Implement the loader in a small module such as `src/ml/inference.py` or
  `src/ml/model_loader.py`; keep W&B imports out of module import-time paths where
  possible so Tabs 1–4 can start without W&B authentication.
- Cache a validated loaded bundle for the process. Do not download on every prediction.
- Resolution order: an explicit configured local bundle path first, then the approved
  W&B project alias when W&B access is configured. Make this order visible in docs.
- Do not silently load a stale cached model if its artifact identity or required bundle
  metadata cannot be verified. Report the source and version in the app's About/help
  text when available.
- Keep model-loading errors isolated to Tab 5. Show a concise message and retain the
  other four tabs.

---

## 5. Phase B — prediction service

Create a pure prediction function that can be tested without launching Gradio or
contacting W&B. It should accept a validated bundle and a profile mapping, then:

1. Build one DataFrame row with exactly the bundle's five feature names in the declared
   order. Do not add `athlete_code`, name, target, group ID, or extras.
2. Accept missing height as unknown. Follow the fitted preprocessing pipeline's handling
   of numeric missing values; do not replace missing height with zero.
3. Validate age and height as finite positive values when supplied, and reject impossible
   values with a friendly message. Derive reasonable UI bounds from the actual training
   data distribution; document the selected bounds and do not silently clip user values.
4. Validate gender, sport, and NOC choices against source data choices. Permit an
   explicit unknown category only if the fitted preprocessor accepts it; explain that
   unfamiliar categories may be less reliable.
5. Call the saved pipeline's `predict_proba` and apply the exact stored threshold using
   `score >= threshold`. Do not tune the threshold in Step 3.
6. Return the binary dataset label, raw uncalibrated score, threshold, and artifact
   identity. Keep this return type small and avoid logging from the pure function.
7. Never persist the user's profile in a module global, local file, browser storage, or
   remote service by default.

Do not alter `src/ml/modeling.py` evaluation semantics to make the UI look stronger. If
input-bound review shows the training data contains unusual values, derive bounds from
the source, record them, and show them to the user.

---

## 6. Phase C — Tab 5 UI

Add `with gr.Tab("5 · Paris 2024 classifier")` while preserving the existing tab order
and behavior. Do not connect Tab 5 to the global medal filters; its inputs explicitly
define a separate profile.

### Inputs

| Field | UI guidance |
|---|---|
| Age | Number or slider in years; bounds derived from the training snapshot; allow unknown only if the model pipeline handles it. |
| Height | Optional number in centimeters; blank means unknown, never zero. |
| Gender | Dropdown from the training category values, including only supported values. |
| Sport | Dropdown from the training table's primary sports. |
| Country/NOC | Searchable dropdown using the app's existing country label/value choices. |

Do not add weight. The plan in `Agent/PLAN.md` predates the validated Step 2 feature
decision and must not override it.

### Outputs and interaction

- Provide a **Classify profile** button and predictable handling for empty or invalid
  inputs.
- Display one of the dataset-specific labels, not “medal likely” or a future prediction.
- If displaying a score, label it “uncalibrated model score” and include a short
  explanation. Consider hiding it when it could be mistaken for an actual chance.
- Show the saved threshold and model version in an information/help panel, not as a
  user-adjustable control.
- Add a short limitations note near the result, not buried in a separate document.
- No automatic per-query W&B logging. Do not include names, athlete codes, or user
  profiles in Gradio event data sent to telemetry.

### Global feature context

If the selected model's existing global permutation importances are shown, display only
aggregate values from the documented artifact. Explain that these describe the fitted
model on the diagnostic holdout and are not causal or user-specific. A negative or near
zero permutation importance must not be presented as “this feature reduces your chance.”

---

## 7. Phase D — optional monitoring

Monitoring must be off by default. Implement only the hooks and documentation until the
user approves remote logging.

If approved, use a dedicated `inference-monitoring` W&B job type in the existing private
project. Log only the fields explicitly approved in section 3. The safe baseline is:

- UTC timestamp bucket (for example, day, not exact user timestamp),
- latency in milliseconds,
- success/failure category,
- predicted class aggregate count,
- optional aggregate feedback count.

Do not log raw age, height, gender, sport, country, scores tied to a query, session IDs,
names, or athlete codes. If feedback is enabled, use a short-lived random client-side
request ID only to associate a click with the active page interaction; never send the
inputs alongside the feedback. No persistent user tracking.

Use an environment flag that is false by default, such as
`ENABLE_INFERENCE_MONITORING=false`. The UI must disclose when monitoring is enabled.
Do not create a W&B run per click; batch aggregate metrics or use a bounded queue with
clear failure behavior. W&B outages must not break predictions.

Do not claim that a monitoring dashboard exists until panels were actually configured
and verified. Record monitoring fields, retention/visibility, and verification in the
handoff notes.

---

## 8. Phase E — deployment boundary

The local app and README can be prepared without deploying. Before publishing externally,
ask the user for the host, repository/Space, visibility, and permission to publish.

If Hugging Face Spaces is approved:

1. Confirm Python/runtime compatibility and the Space SDK settings.
2. Configure `WANDB_API_KEY`, `WANDB_ENTITY=imad1404-esi`, and
   `WANDB_PROJECT=paris2024-ml` only through the Space's secret/environment settings.
3. Do not commit the model bundle or API key. The project artifact must be readable by
   the configured credential.
4. Launch the app with a model-unavailable fallback so W&B API/network failure does not
   take down Tabs 1–4.
5. Smoke-test the deployed app and verify that secrets do not appear in logs, build
   output, browser responses, or repository history.
6. Publish only after the user approves the concrete deployment result.

No deployment target is selected by this prompt. Do not assume Hugging Face Spaces is
approved merely because it appears in the older project plan.

---

## 9. Testing and checkpoints

Add tests for the prediction service and loader using a small fitted fixture or a
monkeypatched fake bundle. Do not make unit tests depend on W&B credentials or network.

Minimum checks for implementation:

```bash
python scripts/check_data.py
python scripts/check_ml_data.py
python -m pytest -q tests/test_ml_data.py tests/test_ml_model.py tests/test_ml_inference.py
python -m pytest -q -W error::DeprecationWarning
```

Also manually confirm:

- App starts without W&B credentials and Tabs 1–4 still work.
- Tab 5 shows a clear unavailable state when no model is available.
- A valid profile is scored by the saved pipeline with the saved threshold.
- Missing height is handled as unknown; invalid values receive friendly errors.
- The profile data is not stored or uploaded when monitoring is disabled.
- The UI never calls the score a calibrated chance or future prediction.

### Checkpoint A — contract and loader

Verify artifact identity, model metadata, exact feature order, stored threshold, and
failure behavior before adding UI code.

### Checkpoint B — pure inference

Verify validation, preprocessing, returned label, score labeling, and no side effects.

### Checkpoint C — UI integration

Verify the fifth tab, unchanged Tabs 1–4, disconnected global filters, copy, and
unavailable state.

### Checkpoint D — monitoring/deployment

Leave remote logging disabled unless approved. Leave deployment unpublished unless the
user approved the host and visibility.

### Checkpoint E — handoff

Update README and `docs/ml_data_notes.md` with how to run locally, artifact source/version,
threshold semantics, limitations, monitoring status, tests, and any deployment links.
Then report completion and wait for the user's next instruction.

---

## 10. Do not carry forward these stale Step 3 assumptions

- The old plan lists weight as an input. The actual trained feature list excludes it.
- The old plan calls the output a “confidence score” and “medal likely.” Those claims
  are unsupported by this retrospective, uncalibrated classifier.
- The original plan requests raw per-query W&B logging. Keep it off by default and do
  not upload profiles without explicit informed approval.
- The old plan assumes W&B Registry access. Use the verified project artifact alias.
- The old plan assumes public Hugging Face deployment. No host or visibility has yet
  been approved.
- The holdout was previously inspected and logistic holdout AP exceeded the selected RF.
  Do not hide this when describing model quality.
