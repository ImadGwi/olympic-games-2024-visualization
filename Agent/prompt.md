You are a senior data/ML engineer. Write a file named step[N].md: a complete implementation plan for STEP [N] of the project below. The plan will be read and executed by a WEAKER AI coding agent, so it must specify everything, with no gaps and no guessing.

## PROJECT
Team project "Advanced ML Deployment & Rich Analytics with Gradio & W&B" on the Paris 2024 Olympics.
- Dataset (Kaggle): https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games
  (Data tab: https://www.kaggle.com/datasets/piterfm/paris-2024-olympic-summer-games/data)
  The CSV files are already in ./data
- Final product: one Gradio app with 5 tabs, tracked and monitored with Weights & Biases, deployed on Hugging Face Spaces.

## THE 3 STEPS (write only step [N])
- Step 1: Data layer + analytics dashboard, Gradio Tabs 1-4.
  - Global filters: Country (NOC) multiselect, Sport multiselect, Gold/Silver/Bronze checkboxes. They must update all tabs.
  - Tab 1: KPIs (athletes, countries, sports, medals, events), medal donut, Top-10 standings bar.
  - Tab 2: choropleth map, Continent > Country > Sport > Medal hierarchy, grouped bars.
  - Tab 3: athlete search -> profile card (name, NOC, height, weight, coach, disciplines, image), age violin/box, gender charts.
  - Tab 4: schedule Gantt, Paris venue map.
- Step 2: ML model + W&B.
  - Choose the problem: classification, regression or clustering.
  - Define the exact input and output of the model.
  - Feature engineering, baseline vs advanced model, metrics.
  - W&B experiment tracking, hyperparameter sweep, dataset and model artifacts, Model Registry.
  - Explainability (SHAP or feature importance).
- Step 3: Tab 5 (AI prediction UI), integration and deployment.
  - Input widgets, prediction + confidence, explanation plot, model loaded from the W&B registry.
  - Inference logging to W&B: inputs, prediction, latency, thumbs up/down feedback.
  - W&B monitoring dashboard (distribution shift, latency).
  - app.py, requirements.txt, README.md, GitHub, Hugging Face Spaces (W&B key as secret).
  - Final deliverables: GitHub repo, public W&B link, live app, video demo.

## WHAT step[N].md MUST CONTAIN
1. Rules for the agent: work in phases, each with a CHECKPOINT; never guess; stop and ask when the data differs from the plan.
2. Goal and "definition of done" (a table of deliverables).
3. Questions the agent must ASK THE USER before coding, each with a default answer. Mark each one "ASK USER".
4. Environment: exact packages with tested versions, install commands, Python version, how to recover if ./data is missing.
5. Exact project/folder structure.
6. How to DISCOVER the data: commands, a profiling script, a schema-guard script, a per-file exploration checklist.
7. A verified data dictionary: for each file, rows x columns, what one row means, keys, join keys, nulls, zeros that mean "missing".
8. A table of KNOWN TRAPS: symptom -> cause -> fix. Find them by actually profiling the data.
9. Full working code for every file, with tests and expected regression numbers.
10. Troubleshooting table: error -> cause -> fix.
11. Manual QA checklist with the expected values.
12. Handoff contract: what the next step needs from this one, and the facts it must know.
13. URLs of reference projects (see below) and what to learn from each.
14. A final section telling the agent to RESEARCH on its own after finishing and propose better ideas to the user. Give search queries and rules for judging ideas.

## HOW YOU MUST WORK
- Research first. Search the web and open the dataset page and the reference projects. Download or profile the real CSVs and check every claim.
- Check CURRENT library versions and breaking changes (for example Gradio 6 and Plotly 7) before writing code.
- Run and test all code you put in the plan. Re-extract the code from the final .md and run the tests again to prove it matches.
- Be honest about anything you could not test or verify, and flag it in the file.
- Style: many clear headings and tables, short sentences, every detail explicit. Output a downloadable .md file.

## REFERENCE PROJECTS (for ideas only; do not copy code, credit them)
- https://github.com/Inesaini/olympics-dashboard  (same course assignment, Streamlit)
- https://github.com/laponjade/Paris_2024_Olympic_Games_Dashboard_Challenge_V1
- https://github.com/yasser392/Paris-2024-Olympic-Games-Dashboard
- https://github.com/mishra-krishna/Olympics-2024-analysis
- https://github.com/chris-ellis-personal/2024-Paris-Olympics-Dashboard
- https://github.com/Iman-Lebnagria/MedalMind  (Gradio + W&B, same assignment)
- https://github.com/kartikpradyumna92/paris2024-olympics-analysis
- Docs: https://www.gradio.app/docs , https://plotly.com/python/ , https://docs.wandb.ai