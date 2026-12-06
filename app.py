import streamlit as st

st.title("SchoolGuard AI")

tin = st.text_area("Nhập tin nhắn")

if st.button("Kiểm tra"):
    st.write(tin)