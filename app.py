
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Lumina | Data Cleaning Studio",
    page_icon="💎",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(120deg,
        #a65bd5 0%,
        #6654c9 35%,
        #168dbd 75%,
        #b75aa8 100%);
    background-attachment: fixed;
}

[data-testid="stSidebar"] {
    background: rgba(27, 28, 78, 0.72);
    border-right: 1px solid rgba(255,255,255,0.3);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    font-size: 32px;
    font-weight: 600;
    color: white;
}

.subtitle {
    color: #eee8ff;
    font-size: 14px;
    margin-bottom: 25px;
}

.glass-card {
    background: rgba(255,255,255,0.15);
    backdrop-filter: blur(18px);
    border: 1px solid rgba(255,255,255,0.35);
    border-radius: 18px;
    padding: 22px;
    color: white;
    box-shadow: 0 8px 30px rgba(25,20,70,0.12);
    margin-bottom: 15px;
}

.metric-label {
    font-size: 14px;
    color: #eeeaff;
}

.metric-value {
    font-size: 29px;
    font-weight: 600;
    color: white;
}

.metric-icon {
    font-size: 25px;
}

.section-title {
    color: white;
    font-size: 21px;
    font-weight: 600;
    margin-top: 12px;
    margin-bottom: 15px;
}

div[data-testid="stDataFrame"] {
    background: rgba(255,255,255,0.9);
    border-radius: 12px;
    padding: 8px;
}

.stButton button {
    background: linear-gradient(90deg,#a86be9,#5a8de8);
    color: white;
    border: 1px solid rgba(255,255,255,0.4);
    border-radius: 10px;
    font-weight: 500;
    padding: 9px 20px;
}

.stDownloadButton button {
    background: linear-gradient(90deg,#8c68e8,#28a9c5);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

h1, h2, h3, p, label {
    color: white;
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.15);
    backdrop-filter: blur(15px);
    border: 1px solid rgba(255,255,255,0.35);
    border-radius: 16px;
    padding: 15px;
}

[data-testid="stMetricLabel"] {
    color: #f0eaff !important;
}

[data-testid="stMetricValue"] {
    color: white !important;
}

.stTabs [data-baseweb="tab"] {
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SAMPLE DATA ----------------
def sample_data():
    return pd.DataFrame({
        "Customer": [
            "Arun", "Priya", "Kavin", "Meena", "Rahul",
            "Divya", "Arun", "Sanjay", "Nisha", "Karthik",
            "Priya", "Ravi"
        ],
        "Department": [
            "Sales", "Marketing", "IT", "Sales", "Finance",
            "IT", "Sales", "Marketing", "Finance", "IT",
            "Marketing", "Sales"
        ],
        "Age": [
            24, 28, np.nan, 32, 26, 29,
            24, np.nan, 31, 27, 28, 35
        ],
        "Salary": [
            25000, 32000, 40000, np.nan, 28000,
            45000, 25000, 35000, 38000, 42000,
            32000, 30000
        ],
        "Sales": [
            12000, 18000, 22000, 15000, np.nan,
            25000, 12000, 20000, 19000, 24000,
            18000, 16000
        ]
    })


# ---------------- SESSION STATE ----------------
if "original" not in st.session_state:
    st.session_state.original = sample_data()

if "cleaned" not in st.session_state:
    st.session_state.cleaned = st.session_state.original.copy()

if "cleaning_done" not in st.session_state:
    st.session_state.cleaning_done = False


# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:20px 0;">
        <div style="font-size:38px;">💎</div>
        <div style="font-size:24px;font-weight:600;letter-spacing:5px;">
            LUMINA
        </div>
        <div style="font-size:11px;color:#d8d5ff;">
            DATA INTELLIGENCE STUDIO
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Overview",
            "🧹 Data Cleaning",
            "📊 Analytics",
            "📑 Reports"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("""
    <div style="padding:12px;background:rgba(255,255,255,0.12);
    border-radius:12px;">
        <div style="font-size:30px;">👩🏻‍💻</div>
        <b>Data Analyst</b><br>
        <small>Data Management Workspace</small>
    </div>
    """, unsafe_allow_html=True)

    st.caption("Lumina Studio • 2026")


# ---------------- DATA UPLOAD ----------------
st.markdown("""
<div class="main-title">Data Cleaning & Reporting Automation ✨</div>
<div class="subtitle">
Your intelligent workspace for cleaner data and smarter decisions.
</div>
""", unsafe_allow_html=True)

with st.expander("📂 Upload your dataset", expanded=False):

    uploaded_file = st.file_uploader(
        "Upload CSV or Excel file",
        type=["csv", "xlsx"]
    )

    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith(".csv"):
                new_data = pd.read_csv(uploaded_file)
            else:
                new_data = pd.read_excel(uploaded_file)

            st.session_state.original = new_data.copy()
            st.session_state.cleaned = new_data.copy()
            st.session_state.cleaning_done = False

            st.success("Dataset uploaded successfully!")

        except Exception as e:
            st.error(f"Unable to read file: {e}")


# ---------------- DATA INFORMATION ----------------
original = st.session_state.original
cleaned = st.session_state.cleaned

missing = int(original.isnull().sum().sum())
duplicates = int(original.duplicated().sum())
total_records = len(original)
total_columns = len(original.columns)

if original.size > 0:
    quality = (
        100 * (1 - original.isnull().sum().sum() /
               max(original.size, 1))
    )
else:
    quality = 100

quality = max(0, min(100, quality))


# ---------------- OVERVIEW ----------------
if page == "🏠 Overview":

    st.markdown("### Good morning! 👋")
    st.markdown("Here's what's happening with your dataset today.")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("📁 Total Records", total_records)

    with c2:
        st.metric("📋 Total Columns", total_columns)

    with c3:
        st.metric("⚠️ Missing Values", missing)

    with c4:
        st.metric("📑 Duplicates", duplicates)

    st.markdown("### 📊 Data Quality Overview")

    left, right = st.columns([1.5, 1])

    with left:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)

        st.markdown("**Dataset Preview**")
        st.dataframe(original.head(8), use_container_width=True)

        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)

        st.markdown("**Data Quality Score**")

        fig = px.pie(
            values=[quality, 100-quality],
            names=["Complete", "Missing"],
            hole=0.72,
            color_discrete_sequence=["#72e5d0", "#f49cc5"]
        )

        fig.update_layout(
            height=260,
            showlegend=True,
            margin=dict(t=10,b=10,l=10,r=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown(
            f"<h2 style='text-align:center;color:white;'>{quality:.1f}%</h2>",
            unsafe_allow_html=True
        )

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("### ⚙️ System Status")

    a, b, c = st.columns(3)

    a.success("● Dataset Loaded")
    b.success("● Analysis Ready")
    c.success("● Dashboard Active")


# ---------------- DATA CLEANING ----------------
elif page == "🧹 Data Cleaning":

    st.markdown("### 🧹 Data Cleaning Workspace")
    st.write("Identify and fix missing values, duplicates and inconsistent data.")

    st.markdown("#### Before Cleaning")

    a, b, c = st.columns(3)

    a.metric("Missing Values", missing)
    b.metric("Duplicate Rows", duplicates)
    c.metric("Total Rows", total_records)

    st.markdown("#### Cleaning Options")

    fill_missing = st.checkbox(
        "Handle missing values automatically",
        value=True
    )

    remove_duplicates = st.checkbox(
        "Remove duplicate records",
        value=True
    )

    clean_text = st.checkbox(
        "Remove extra spaces from text",
        value=True
    )

    if st.button("✨ Start Data Cleaning", use_container_width=True):

        df = original.copy()

        # Clean column names
        df.columns = df.columns.astype(str).str.strip()

        # Remove extra spaces from text values
        if clean_text:
            for col in df.select_dtypes(include=["object", "string"]).columns:
                df[col] = df[col].apply(
                    lambda x: x.strip() if isinstance(x, str) else x
                )

        # Handle missing values
        if fill_missing:
            for col in df.columns:

                if pd.api.types.is_numeric_dtype(df[col]):
                    if df[col].isnull().any():
                        df[col] = df[col].fillna(df[col].median())

                else:
                    if df[col].isnull().any():
                        mode = df[col].mode()

                        if len(mode) > 0:
                            df[col] = df[col].fillna(mode.iloc[0])
                        else:
                            df[col] = df[col].fillna("Unknown")

        # Remove duplicates
        if remove_duplicates:
            df = df.drop_duplicates()

        st.session_state.cleaned = df
        st.session_state.cleaning_done = True

        st.success("🎉 Data cleaning completed successfully!")

    if st.session_state.cleaning_done:

        cleaned = st.session_state.cleaned

        st.markdown("#### After Cleaning")

        x, y, z = st.columns(3)

        x.metric("Remaining Missing Values",
                 int(cleaned.isnull().sum().sum()))

        y.metric("Remaining Duplicates",
                 int(cleaned.duplicated().sum()))

        z.metric("Cleaned Records", len(cleaned))

        st.markdown("#### Cleaned Dataset Preview")

        st.dataframe(cleaned, use_container_width=True)

        csv = cleaned.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Cleaned Dataset",
            data=csv,
            file_name="cleaned_dataset.csv",
            mime="text/csv",
            use_container_width=True
        )


# ---------------- ANALYTICS ----------------
elif page == "📊 Analytics":

    st.markdown("### 📊 Data Analytics")
    st.write("Explore your dataset through interactive visualizations.")

    df = st.session_state.cleaned

    if df.empty:
        st.warning("Your dataset is empty.")
    else:

        numeric_cols = df.select_dtypes(
            include=np.number
        ).columns.tolist()

        categorical_cols = df.select_dtypes(
            exclude=np.number
        ).columns.tolist()

        if numeric_cols:

            selected = st.selectbox(
                "Choose a numeric column",
                numeric_cols
            )

            fig = px.histogram(
                df,
                x=selected,
                title=f"Distribution of {selected}",
                color_discrete_sequence=["#c59bff"]
            )

            fig.update_layout(
                paper_bgcolor="rgba(255,255,255,0.12)",
                plot_bgcolor="rgba(255,255,255,0.05)",
                font_color="white"
            )

            st.plotly_chart(fig, use_container_width=True)

            if len(numeric_cols) >= 2:

                st.markdown("#### Relationship Analysis")

                fig2 = px.scatter(
                    df,
                    x=numeric_cols[0],
                    y=numeric_cols[1],
                    color_discrete_sequence=["#74e5d0"]
                )

                fig2.update_layout(
                    paper_bgcolor="rgba(255,255,255,0.12)",
                    plot_bgcolor="rgba(255,255,255,0.05)",
                    font_color="white"
                )

                st.plotly_chart(fig2, use_container_width=True)

        if categorical_cols:

            st.markdown("#### Category Analysis")

            category = st.selectbox(
                "Choose a category column",
                categorical_cols
            )

            counts = df[category].fillna("Missing").astype(str).value_counts()

            fig3 = px.bar(
                x=counts.index,
                y=counts.values,
                labels={"x": category, "y": "Count"},
                color=counts.values,
                color_continuous_scale="Purples"
            )

            fig3.update_layout(
                paper_bgcolor="rgba(255,255,255,0.12)",
                plot_bgcolor="rgba(255,255,255,0.05)",
                font_color="white",
                coloraxis_showscale=False
            )

            st.plotly_chart(fig3, use_container_width=True)

        if not numeric_cols and not categorical_cols:
            st.info("No analyzable columns found.")


# ---------------- REPORTS ----------------
elif page == "📑 Reports":

    st.markdown("### 📑 Automated Data Quality Report")
    st.write("Your dataset summary and cleaning results.")

    df = st.session_state.cleaned

    if df.empty:
        st.warning("No records available for reporting.")
    else:

        st.markdown('<div class="glass-card">', unsafe_allow_html=True)

        st.markdown("#### Dataset Summary")

        st.write(f"**Generated on:** {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        st.write(f"**Total Records:** {len(original)}")
        st.write(f"**Total Columns:** {len(original.columns)}")
        st.write(f"**Missing Values Before Cleaning:** {int(original.isnull().sum().sum())}")
        st.write(f"**Duplicate Rows Before Cleaning:** {int(original.duplicated().sum())}")
        st.write(f"**Missing Values After Cleaning:** {int(df.isnull().sum().sum())}")
        st.write(f"**Duplicate Rows After Cleaning:** {int(df.duplicated().sum())}")
        st.write(f"**Final Records:** {len(df)}")

        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("#### Column Information")

        report = pd.DataFrame({
            "Column": df.columns,
            "Data Type": [str(df[col].dtype) for col in df.columns],
            "Missing Values": [int(df[col].isnull().sum()) for col in df.columns],
            "Unique Values": [int(df[col].nunique()) for col in df.columns]
        })

        st.dataframe(report, use_container_width=True)

        report_text = f"""
LUMINA - DATA CLEANING REPORT
================================

Generated: {datetime.now()}

Total Records Before Cleaning: {len(original)}
Total Records After Cleaning: {len(df)}

Total Columns: {len(original.columns)}

Missing Values Before Cleaning: {int(original.isnull().sum().sum())}
Duplicate Rows Before Cleaning: {int(original.duplicated().sum())}

Missing Values After Cleaning: {int(df.isnull().sum().sum())}
Duplicate Rows After Cleaning: {int(df.duplicated().sum())}

Final Data Quality: {100 * (1 - df.isnull().sum().sum() / max(df.size, 1)):.2f}%

REPORT GENERATED SUCCESSFULLY
"""

        st.download_button(
            "⬇️ Download Data Quality Report",
            data=report_text,
            file_name="data_quality_report.txt",
            mime="text/plain",
            use_container_width=True
        )

st.markdown("---")

st.markdown(
    "<p style='text-align:center;color:white;font-size:12px;'>"
    "💎 Lumina Data Intelligence Studio | Built with Python & Streamlit"
    "</p>",
    unsafe_allow_html=True
)
