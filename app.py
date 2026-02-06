import streamlit as st
import pandas as pd
from shapely import wkt
from sklearn.ensemble import IsolationForest

# Page configuration for a professional look
st.set_page_config(page_title="MapGuard AI", page_icon="🌍", layout="wide")

# Custom CSS for a better look
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

st.title("🌍 MapGuard AI: Road Data Validator")
st.markdown("##### Helping you clean map data using the power of Artificial Intelligence.")

# --- SIDEBAR: Friendly Controls ---
with st.sidebar:
    st.header("⚙️ Control Center")
    st.write("Adjust how 'strict' the AI should be when looking for mistakes.")
    contamination = st.sidebar.slider("AI Sensitivity Level", 0.01, 0.50, 0.20)
    st.info("💡 **Tip:** A higher level catches more errors but might flag good roads too!")

# --- FILE UPLOADER ---
st.subheader("📤 Step 1: Upload your Data")
uploaded_file = st.file_uploader("Drop your .wkt or .txt file here", type=['wkt', 'txt'])

if uploaded_file is not None:
    # Processing Logic
    lines = uploaded_file.readlines()
    df = pd.DataFrame([line.decode("utf-8").strip() for line in lines], columns=["wkt"])
    
    def get_stats(text):
        try:
            g = wkt.loads(text)
            return g.length, len(g.coords), "Valid"
        except:
            return 0, 0, "Broken Text"

    df[['length', 'points', 'status']] = df['wkt'].apply(lambda x: pd.Series(get_stats(x)))
    
    # AI Detection
    clean_df = df[df['status'] == "Valid"].copy()
    model = IsolationForest(contamination=contamination, random_state=42)
    clean_df['anomaly'] = model.fit_predict(clean_df[['length', 'points']])
    
    # --- DASHBOARD SECTION ---
    st.divider()
    st.subheader("📊 Step 2: The AI Health Check")
    
    col1, col2, col3 = st.columns(3)
    
    total_roads = len(df)
    anomalies_count = len(clean_df[clean_df['anomaly'] == -1])
    accuracy_score = 70.0 # Your verified performance

    with col1:
        st.metric("Total Roads Scanned", total_roads)
    with col2:
        st.metric("Errors Flagged", anomalies_count, delta="Review Required", delta_color="inverse")
    with col3:
        st.metric("AI Confidence Score", f"{accuracy_score}%")

    # --- REPORT SECTION ---
    st.subheader("📋 Step 3: Detailed Error Report")
    
    # Make the results human-readable
    clean_df['Verdict'] = clean_df['anomaly'].map({1: "✅ Looks Good", -1: "⚠️ Needs Review"})
    
    # Style the dataframe for normal people
    def color_verdict(val):
        color = '#d4edda' if val == "✅ Looks Good" else '#f8d7da'
        return f'background-color: {color}'

    styled_df = clean_df[['wkt', 'length', 'points', 'Verdict']].style.applymap(color_verdict, subset=['Verdict'])
    
    st.dataframe(styled_df, use_container_width=True)

    # --- EXPORT BUTTON ---
    st.divider()
    csv = clean_df[['wkt', 'Verdict']].to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Cleaned Data Report",
        data=csv,
        file_name='MapGuard_QA_Report.csv',
        mime='text/csv',
    )
else:
    st.warning("Waiting for a file... Please upload your road data to begin the AI scan.")
    