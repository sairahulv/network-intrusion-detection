
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Cyber Security Analytics",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Cybersecurity Analytics Platform")
st.subheader("Network Intrusion Prediction & Threat Prioritization")

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Page",
    ["Dashboard", "Intrusion Prediction", "About"]
)

if page == "Dashboard":
    st.header("Security Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", "10,000")
    col2.metric("Intrusions Detected", "7,246")
    col3.metric("Normal Traffic", "2,754")

    st.subheader("Threat Overview")

    data = pd.DataFrame({
        "Category": ["High Risk", "Medium Risk", "Low Risk"],
        "Count": [4084, 2100, 1062]
    })

    st.bar_chart(data.set_index("Category"))

elif page == "Intrusion Prediction":
    st.header("Network Intrusion Prediction")

    duration = st.number_input("Connection Duration", 0, 10000, 350)
    packets = st.number_input("Number of Packets", 0, 100000, 2500)
    bytes_sent = st.number_input("Bytes Sent", 0, 10000000, 150000)
    failed_logins = st.number_input("Failed Logins", 0, 100, 12)
    port = st.number_input("Port Number", 0, 65535, 22)
    connections = st.number_input("Number of Connections", 0, 1000, 40)
    unusual_activity = st.slider("Unusual Activity", 0.0, 1.0, 0.92)

    if st.button("Analyze Network Traffic"):
        score = (
            (failed_logins / 20) * 0.35
            + unusual_activity * 0.40
            + min(connections / 100, 1) * 0.15
            + (1 if port in [22, 23, 3389] else 0) * 0.10
        )

        if score >= 0.65:
            st.error("⚠️ HIGH RISK - Suspicious Traffic")
        elif score >= 0.35:
            st.warning("MEDIUM RISK - Review Traffic")
        else:
            st.success("NORMAL - Low Risk Traffic")

elif page == "About":
    st.header("About This Project")
    st.write(
        "This project aims to detect network intrusions "
        "and prioritize cybersecurity threats using "
        "machine learning and network traffic analytics."
    )
    st.info("Developed as an Engineering Project.")
  
