# Project Plan: Paris 2024 Olympics – Gradio + ML + W&B

Data is in `./data` (CSV files from Kaggle).

---

## Step 1: Data & Analytics Dashboard (Gradio Tabs 1–4)

### Setup
- Load CSVs: `athletes`, `medals`, `medallists`, `events`, `schedules`, `teams`, `venues`, `nocs`
- Clean + merge into one master DataFrame
- Add a `continent` column (map NOC → continent)

### Global Filters
- Multiselect: Country (NOC), Sport
- Checkboxes: Gold / Silver / Bronze
- One `filter_data()` function used by all tabs

### Tab 1: Overview
- KPI cards: Athletes, Countries, Sports, Medals, Events
- Medal donut chart
- Top 10 medal standings bar chart

### Tab 2: Global & Continental
- Choropleth map (medals by country)
- Sunburst/treemap: Continent → Country → Sport → Medal
- Grouped bar chart for comparison

### Tab 3: Athletes
- Dropdown/search → **Athlete Profile Card** (name, NOC, height, weight, coach, disciplines, image)
- Age violin/box plot
- Gender distribution chart

### Tab 4: Arena & Schedule
- Gantt/timeline of events
- Paris venue scatter map (`scatter_mapbox`)

---

## Step 2: Machine Learning Model + W&B Tracking

### 2.1 Choose the Problem (pick one)

| Option | Type | Input (X) | Output (y) |
|---|---|---|---|
| **A. Athlete medal prediction** *(recommended)* | Classification | age, height, weight, gender, sport, country (NOC) | `Medal` / `No medal` + probability |
| B. Country medal count | Regression | team size, nb. sports, nb. events, avg age/height/weight | Number of medals (e.g. `12`) |
| C. Sport clustering | Clustering | avg height, weight, age per sport | Cluster ID (e.g. "Cluster 2") |

### 2.2 Build the Training Table (Option A)
- One row = one athlete
- **Label:** `1` if the athlete appears in `medallists`, else `0`
- **Features:** age (from birth date), height, weight, gender, sport, NOC
- Optional extra features: country team size, country's number of sports
- ⚠️ **Avoid data leakage:** never use medal columns as features

### 2.3 Preprocessing
- Fill missing height/weight (median per sport)
- One-hot / target encode `sport`, `NOC`
- Scale numeric features (for Logistic Regression)
- Train/test split (80/20, stratified)
- ⚠️ **Class imbalance:** few athletes win medals → use `class_weight="balanced"` or SMOTE

### 2.4 Train Models
- **Baseline:** Logistic Regression
- **Advanced:** Random Forest / XGBoost
- Output of each model: `predict_proba()` → probability of winning a medal (this is the **confidence score**)
- Metrics: F1, Precision/Recall, ROC-AUC (not accuracy alone, because of imbalance)
- Compare in a table + confusion matrix

### 2.5 W&B Experiment Tracking
- `wandb.init()` for every run
- **Log:** hyperparameters, metrics, ROC curve, confusion matrix
- Run a **hyperparameter sweep** (e.g. `n_estimators`, `max_depth`, `learning_rate`)

### 2.6 W&B Artifacts & Registry
- **Dataset artifact:** save the cleaned training CSV (versioned)
- **Model artifact:** save best model as `model.pkl` (+ encoder/scaler)
- Link best model to **Model Registry** with alias `production`

### 2.7 Explainability
- Global: feature importance bar chart
- Local (per prediction): SHAP waterfall / force plot
- Log plots to W&B

---

## Step 3: ML Tab, Monitoring & Deployment

### 3.1 Tab 5: AI Prediction UI

**Inputs (Gradio widgets)**

| Widget | Field |
|---|---|
| Slider | Age |
| Slider / Number | Height (cm), Weight (kg) |
| Radio | Gender |
| Dropdown | Sport |
| Dropdown | Country (NOC) |
| Button | **Predict** |

**Outputs**
- Prediction label: `🏅 Medal likely` / `No medal`
- Confidence score (e.g. `78%`) → `gr.Label`
- SHAP / feature importance plot → `gr.Plot`
- Short text: "Top factors: sport, height…"

**Model loading**
- Download model artifact from W&B Registry at app start
- Cache locally as fallback if W&B is unavailable

### 3.2 Inference Logging to W&B
- **Log per query:** inputs, predicted label, confidence
- **Log latency:** time between click and result (seconds)
- **Feedback:** 👍 / 👎 buttons → log with the query ID
- Store everything in a `wandb.Table` / `wandb.log`

### 3.3 W&B Monitoring Dashboard
- Panel: prediction distribution over time (**distribution shift**)
- Panel: input feature histograms vs. training data
- Panel: latency line chart
- Panel: 👍 / 👎 ratio

### 3.4 Deployment
- `app.py` (all 5 tabs combined)
- `requirements.txt` (gradio, plotly, pandas, scikit-learn, xgboost, shap, wandb)
- `README.md` (description, setup, screenshots, links)
- Push to GitHub
- Deploy on Hugging Face Spaces
  - Add `WANDB_API_KEY` as a **Secret**
  - Include `data/` or load it from a public URL

### 3.5 Final Deliverables
- GitHub repo
- Public W&B project link
- Live Gradio app
- Video demo: analytics tabs + ML UI + W&B dashboard

---

## Suggested Team Split (3–4 members)

| Member | Focus |
|---|---|
| 1 | Step 1: Tabs 1–2 |
| 2 | Step 1: Tabs 3–4 |
| 3 | Step 2: ML + W&B |
| 4 (or all) | Step 3: Integration, deploy, video |

**Note:** Every member must contribute to both ML and Gradio, so rotate tasks or pair up.