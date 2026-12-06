import streamlit as st
from google import genai

st.title("SchoolGuard AI")

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

tin = st.text_area("Nhập tin nhắn cần kiểm tra")

if st.button("Kiểm tra"):
    if tin.strip():
        try:
            ketqua = client.models.generate_content(
                model="gemini-3.8-flash",
                contents="Phân tích mức độ nguy cơ và đề xuất cách xử lý an toàn cho tin nhắn sau: " + tin
            )
            st.write(ketqua.text)
        except Exception:
            st.error("Lỗi kết nối Gemini hoặc vượt hạn mức API.")
    else:
        st.warning("Vui lòng nhập tin nhắn.")
