
import streamlit as st
import pandas as pd
from config import talk

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="MySQL SQL Dashboard",
    page_icon="🗄️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b, #172554);
    color: white;
}

/* Remove top padding */
.block-container {
    padding-top: 2rem;
}

/* Main Heading */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #38bdf8;
    margin-bottom: 5px;
}

.sub-title {
    text-align: center;
    color: #cbd5e1;
    font-size: 17px;
    margin-bottom: 35px;
}

/* SQL Card */
.sql-card {
    background: rgba(255,255,255,0.08);
    padding: 25px;
    border-radius: 15px;
    border: 1px solid rgba(255,255,255,0.15);
    margin-bottom: 20px;
}

/* Input Label */
label {
    color: #7dd3fc !important;
    font-weight: 600 !important;
}

/* Text Input */
.stTextInput input {
    background-color: #0f172a !important;
    color: white !important;
    border: 1px solid #38bdf8 !important;
    border-radius: 10px !important;
    padding: 14px !important;
}

/* Button */
.stButton button {
    background: linear-gradient(90deg, #0284c7, #2563eb);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 30px;
    font-weight: bold;
    width: 100%;
    transition: 0.3s;
}

.stButton button:hover {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    transform: scale(1.02);
    color: white;
}

/* Result Heading */
.result-title {
    color: #38bdf8;
    font-size: 25px;
    font-weight: bold;
    margin-top: 25px;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background: rgba(255,255,255,0.08);
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #334155;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #38bdf8;
    border-radius: 10px;
    overflow: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">🗄️ MYSQL SQL DASHBOARD</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Execute SQL Queries • Connect Database • Analyze Results</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- DATABASE STATUS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.info("🛢️ Database: MySQL")

with col2:
    st.info("🐍 Backend: Python")

with col3:
    st.info("⚡ Interface: Streamlit")


# ---------------- SQL INPUT SECTION ----------------
st.markdown("## 💻 SQL Query Editor")

st.markdown(
    '<div class="sql-card">Enter your SQL query below and execute it directly on your MySQL database.</div>',
    unsafe_allow_html=True
)

i = st.text_input(
    "Enter SQL Query",
    placeholder="Example: SELECT * FROM employees;"
)

if st.button("🚀 Execute SQL Query"):

    if i.strip() == "":
        st.warning("⚠️ Please enter a SQL query first.")

    else:
        try:
            conn = talk()

            with st.spinner("Executing your SQL query..."):

                df = pd.read_sql(i, conn)

            st.success("✅ Query executed successfully!")

            # ---------------- RESULTS ----------------
            st.markdown(
                '<div class="result-title">📊 Query Results</div>',
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Total Rows", len(df))

            with col2:
                st.metric("Total Columns", len(df.columns))

            st.dataframe(
                df,
                use_container_width=True,
                height=400
            )

            # Download Button
            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Results as CSV",
                data=csv,
                file_name="mysql_results.csv",
                mime="text/csv"
            )

            conn.close()

        except Exception as e:
            st.error(f"❌ Error: {e}")

st.divider()

# ---------------- FOOTER ----------------
st.markdown(
    """
    <center>
        <p style='color:#94a3b8;'>
            Built with ❤️ using Python | MySQL | Streamlit
        </p>
    </center>
    """,
    unsafe_allow_html=True
)
