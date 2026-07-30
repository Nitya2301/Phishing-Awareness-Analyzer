
import streamlit as st
from analyzer import *
from utils import generate_reason, create_gauge
from report import generate_pdf
from database import clear_history

# ---------------- Page Settings ----------------
import streamlit as st

st.set_page_config(
    page_title="Phishing Awareness Analyzer",
    page_icon="🛡️",
    layout="wide"
)


from database import (
    create_database,
    save_scan,
    get_history,
    total_scans,
    phishing_count,
    safe_count
)
create_database()
# ---------------- Load CSS ----------------
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- Sidebar ----------------

# ---------------- Main Title ----------------
st.markdown(
    """
    <h1 class="main-title">
        🛡️ Phishing Awareness Analyzer
    </h1>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <p class="subtitle">
        Detect phishing emails using intelligent rule-based analysis
    </p>
    """,
    unsafe_allow_html=True,
)
st.divider()
st.subheader("📊 Dashboard Overview")


# ---------------- Metrics ----------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Emails Scanned", total_scans())
col2.metric("Threats Found", phishing_count())
col3.metric("Safe Emails", safe_count())

accuracy = 0
if total_scans() > 0:
    accuracy = round((safe_count() / total_scans()) * 100)

col4.metric("Safe %", f"{accuracy}%")

st.divider()

# ---------------- Input Section ----------------
st.subheader("📧 Analyze Email")

email = st.text_area(
    "Paste Email or Message",
    height=250,
    placeholder="Paste an email here..."
)

uploaded_file = st.file_uploader(
    "Upload a TXT file",
    type=["txt"]
)

if st.button("🔍 Analyze"):

    message = email

    if uploaded_file is not None:
        message = uploaded_file.read().decode("utf-8")

    if message.strip() == "":
        st.warning("Please paste an email or upload a file.")
    else:

        keywords = detect_keywords(message)
        links = detect_links(message)
        short_links = detect_shortened_links(links)
        urgency = detect_urgency(message)
        passwords = detect_password_request(message)

        suspicious_domains = detect_suspicious_domains(links)
        ip_urls = detect_ip_urls(links)
        dangerous_files = detect_dangerous_files(message)
        exclamation = detect_excessive_exclamation(message)

        score = calculate_score(
        keywords,
        links,
        short_links,
        urgency,
        passwords,
        suspicious_domains,
        ip_urls,
        dangerous_files,
        exclamation
    )
        suspicious_domains = detect_suspicious_domains(links)

        ip_urls = detect_ip_urls(links)

        dangerous_files = detect_dangerous_files(message)

        exclamation = detect_excessive_exclamation(message)
        level = risk_level(score)

        save_scan(message, score, level)

        st.success("Analysis Completed")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Risk Score", f"{score}/100")

        with col2:
            st.metric("Risk Level", level)
        st.plotly_chart(create_gauge(score), use_container_width=True)

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("🔑 Keywords")

            if keywords:
                for k in keywords:
                    st.error(k)
            else:
                st.success("No suspicious keywords")


        with col2:

            st.subheader("🔗 Links")

            if links:
                for l in links:
                    st.warning(l)
            else:
                st.success("No links found")

        st.subheader("🚩 Red Flags")

        flags = []

        if keywords:
            flags.append("Suspicious keywords detected")

        if links:
            flags.append("Contains URL")

        if short_links:
            flags.append("Uses shortened URL")

        if urgency:
            flags.append("Creates urgency")

        if passwords:
            flags.append("Requests sensitive information")

        if flags:

            for f in flags:
                st.error(f)

        else:
            st.success("No red flags detected")

        st.subheader("🔗 Detected Links")

        if links:
            for link in links:
                st.code(link)
        else:
            st.success("No links detected")


        st.subheader("🔗 Shortened Links")

        if short_links:
            for link in short_links:
                st.warning(link)
        else:
            st.success("No shortened links")

        st.subheader("⚠️ Urgency Indicators")

        if urgency:
            for word in urgency:
                st.error(word)
        else:
            st.success("No urgency detected")

        st.subheader("🔒 Sensitive Information Requests")

        if passwords:
            for word in passwords:
                st.error(word)
        else:
            st.success("No password/OTP request")

     
        st.subheader("📝 Analysis Summary")

        summary = generate_reason(score)

        st.info(summary)

        pdf_file = generate_pdf(
            score,
            level,
            keywords,
            links,
            flags,
            summary
        )

        with open(pdf_file, "rb") as file:
            st.download_button(
                label="📄 Download PDF Report",
                data=file,
                file_name="Phishing_Report.pdf",
                mime="application/pdf"
            )

        st.subheader("📊 Analysis Statistics")

        c1,c2,c3,c4,c5=st.columns(5)

        c1.metric("Keywords",len(keywords))
        c2.metric("Links",len(links))
        c3.metric("Short Links",len(short_links))
        c4.metric("Urgency",len(urgency))
        c5.metric("Sensitive Requests",len(passwords))


st.divider()

st.subheader("📜 Scan History")

search = st.text_input("🔍 Search Emails")

history = get_history()

if search:
    history = history[
        history["email"].str.contains(
            search,
            case=False,
            na=False
        )
    ]
if st.button("🗑️ Clear History"):
    clear_history()
    st.success("History cleared successfully!")
    st.rerun()
if not history.empty:
    st.dataframe(history, use_container_width=True)
else:
    st.info("No scans available.")


import plotly.express as px

col1, col2 = st.columns(2)

# ---------------- Pie Chart ----------------
history = get_history()

if not history.empty:

    col1, col2 = st.columns(2)

    # ---------------- Donut Chart ----------------
    with col1:

        labels = ["Safe", "Threat"]

        values = [
            safe_count(),
            phishing_count()
        ]

        fig = px.pie(
            values=values,
            names=labels,
            title="📧 Email Classification",
            color=labels,
            color_discrete_map={
                "Safe": "#60A5FA",
                "Threat": "#1D4ED8"
            }
        )

        fig.update_traces(
            hole=0.45,
            textinfo="percent+label",
            marker=dict(line=dict(color="white", width=2))
        )

        fig.update_layout(
            title_x=0.5,
            height=420,
            margin=dict(l=10, r=10, t=50, b=10)
        )

        st.plotly_chart(fig, use_container_width=True)

    # ---------------- Line Chart ----------------
    with col2:

        fig = px.line(
            history,
            x="id",
            y="risk_score",
            title="📈 Risk Score History",
            markers=True
        )

        fig.update_traces(
            line=dict(color="#2563EB", width=4),
            marker=dict(size=10)
        )

        fig.update_layout(
            title_x=0.5,
            height=420,
            xaxis_title="Scan ID",
            yaxis_title="Risk Score",
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(fig, use_container_width=True)

else:
    st.info("📭 No scan history available. Analyze an email to generate charts.")