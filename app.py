
import streamlit as st
import pandas as pd
from logic import check_study
from data_store import load_records, save_record

st.set_page_config(page_title="Study Time Tracker", page_icon="📚")
st.title("📚 Study Time Tracker")
st.write("Record your study time and track your learning.")

st.subheader("Add Study Record")

with st.form("study_form"):
    subject = st.text_input("Subject")
    duration = st.number_input("Duration (minutes)", min_value=0, max_value=241, step=1)
    submit = st.form_submit_button("Save Record")

    if submit:
        valid, message, level = check_study(subject, duration)
        if valid:
            save_record(subject.strip(), duration, level)
            st.success("Study record saved successfully!")
        else:
            st.error(message)

st.subheader("Study History")
records = load_records()

if records:
    st.dataframe(pd.DataFrame(records), use_container_width=True)
else:
    st.info("No study records yet.")
