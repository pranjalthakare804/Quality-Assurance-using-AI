Automated Vector Geometry QA Pipeline
Developed by: Pranjal

Challenge: Option B – Machine Learning Based Geometry Validation

📌 Project Overview
This project provides an automated solution for validating road and river geometries in WKT (Well-Known Text) format. By combining rule-based checks with Unsupervised Machine Learning, the system detects geometric anomalies—such as digitizing errors, "spikes," or "scribbles"—that traditional validation methods often miss.

🛠️ Tech Stack
Language: Python 3.x

Libraries: Pandas (Data Handling), Shapely (Geometry Processing), Scikit-Learn (Machine Learning), Matplotlib/Seaborn (Visualization)

🚀 The Pipeline
The system operates in four distinct stages to ensure data integrity:

Stage 1: Rule-Based Validation

Uses shapely.wkt to load geometries.

Automatically rejects "Broken Text" or malformed WKT strings.

Stage 2: Feature Engineering

Calculates the "DNA" of each line: Total Length and Coordinate Point Count.

Stage 3: AI Anomaly Detection

Implements an Isolation Forest algorithm.

It learns the "normal" relationship between length and complexity to flag outliers.

Stage 4: Evaluation & Reporting

Generates a QA_results.csv with a clear "Pass/Fail" verdict for every row.

📊 Results & Performance
Accuracy: 70%

Recall: 67% (Optimized to catch the majority of real-world anomalies).

Precision: High confidence in flagged errors, reducing manual review time for cartographic experts.

📖 Training Instructions
To improve the model's accuracy or adapt it to different map scales:

Add Examples: Simply add more "Clean" (correct) WKT rows to the source file. The model is unsupervised and will retrain on the new baseline.

Adjust Strictness: In the logic file, tune the contamination parameter.

Increase it (e.g., 0.25) to catch more subtle errors.

Decrease it (e.g., 0.10) to reduce false alarms.

📂 File Structure
logic_main.ipynb: Core detection engine.

evaluation_report.ipynb: Visualization and performance metrics.

QA_results.csv: The final error report for the client.

data.wkt: Input dataset.