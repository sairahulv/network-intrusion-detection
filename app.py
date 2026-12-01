import streamlit as st
import pandas as pd
from model import train_model

st.set_page_config(
    page_title="Cybersecurity Analytics",
    page_icon="🛡️",
    layout="wide"
)

@st.cache_resource
def load_model():
    return train_model()

model, dataset, accuracy = load_model()

st.title("🛡️ Cybersecurity Analytics Platform")
st.caption("Machine Learning-Based Network Intrusion Prediction")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Intrusion Prediction", "About"]
)

if page == "Dashboard":
    st.header("Security Dashboard")

    total = len(dataset)
    intrusions = int(dataset["intrusion"].sum())
    normal = total - intrusions

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Records", f"{total:,}")
    c2.metric("Intrusions", f"{intrusions:,}")
    c3.metric("Normal Traffic", f"{normal:,}")

    st.metric("Model Accuracy", f"{accuracy * 100:.2f}%")

    st.subheader("Network Traffic Distribution")
    st.bar_chart(
        dataset["intrusion"].value_counts().rename(
            index={0: "Normal", 1: "Intrusion"}
        )
    )

    st.subheader("Threat Prioritization")
    st.write("High-risk network activity requires immediate attention.")

elif page == "Intrusion Prediction":
    st.header("Analyze Network Traffic")

    duration = st.number_input("Connection Duration", 0, 10000, 350)
    packets = st.number_input("Number of Packets", 0, 100000, 2500)
    bytes_sent = st.number_input("Bytes Sent", 0, 10000000, 150000)
    failed_logins = st.number_input("Failed Logins", 0, 100, 12)
    port = st.number_input("Port Number", 0, 65535, 22)
    connections = st.number_input("Connections", 0, 1000, 40)
    unusual_activity = st.slider("Unusual Activity", 0.0, 1.0, 0.92)

    if st.button("Predict Intrusion"):
        traffic = pd.DataFrame([{
            "duration": duration,
            "packets": packets,
            "bytes_sent": bytes_sent,
            "failed_logins": failed_logins,
            "port": port,
            "connections": connections,
            "unusual_activity": unusual_activity
        }])

        prediction = model.predict(traffic)[0]
        probability = model.predict_proba(traffic)[0][1]

        st.metric("Intrusion Probability", f"{probability * 100:.2f}%")

        if prediction == 1:
            if probability >= 0.75:
                st.error("HIGH RISK - Intrusion Detected")
            else:
                st.warning("MEDIUM RISK - Suspicious Traffic")
        else:
            st.success("LOW RISK - Normal Traffic")

elif page == "About":
    st.header("About the Project")
    st.write("""
    This platform uses a Random Forest machine learning
    model to predict network intrusions using synthetic
    network traffic data.

    It also provides security analytics and threat
    prioritization to support cybersecurity monitoring.
    """)
    
