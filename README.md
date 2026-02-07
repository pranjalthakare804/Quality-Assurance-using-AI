# MapGuard AI 🛰️ 
### Automated Geometric Quality Assurance for Cartographic Data

**MapGuard AI** is a machine-learning-powered tool designed to automate the quality assurance (QA) process for vector map data (roads, rivers, and boundaries). While manual QA is slow and prone to human error, MapGuard AI uses an Unsupervised Anomaly Detection model to flag digitizing errors instantly.

---

## 🚀 Live Demo
**Check out the live application here:** 👉 [**[PASTE_YOUR_STREAMLIT_URL_HERE]**]

---

## 📊 Key Features
* **70% Model Accuracy:** Powered by an **Isolation Forest** algorithm trained to detect geometric anomalies like spikes, self-intersections, and invalid lengths.
* **Interactive UI:** A "Fun & Friendly" dashboard built with Streamlit, designed for non-technical editors.
* **Dynamic Sensitivity Slider:** Users can tune the AI's strictness in real-time to catch more or fewer errors based on their needs.
* **Instant QA Reports:** Download a CSV report of all flagged anomalies with a single click.

---

## 🖥️ User Interface (UI) Highlights
I designed the UI to be intuitive for "normal people" who aren't data scientists:
1.  **Metric Cards:** High-visibility cards show the total number of records processed and the AI's confidence score.
2.  **Color-Coded Status:** * ✅ **Looks Good**: Verified geometries that passed the AI check.
    * ⚠️ **Needs Review**: Flagged anomalies that require human attention.
3.  **Visualization:** A summary of data distribution so users can see the "health" of their map data at a glance.



---

## 🛠️ Technical Stack
* **Language:** Python
* **Machine Learning:** Scikit-Learn (Isolation Forest)
* **Geospatial Logic:** Shapely (for WKT processing)
* **Web Framework:** Streamlit
* **Data Handling:** Pandas & Matplotlib

---

## 📂 Project Structure
* `app.py`: The main Streamlit web application.
* `logic_main.ipynb`: The core data science logic and model development.
* `roads.wkt`: Sample dataset for testing the validator.
* `requirements.txt`: List of dependencies for cloud deployment.

---

## 👨‍💻 About the Developer
Developed by **Pranjal**, a 21-year-old developer passionate about bridging the gap between Machine Learning and real-world utility. This project was built solo for the 2026 AI Quality Assurance Hackathon.