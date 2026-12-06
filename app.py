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
            with st.spinner("Đang phân tích..."):
                ketqua = client.models.generate_content(
                    model="gemini-3.7-flash",
                    contents="Phân tích ngắn gọn nguy cơ và cách xử lý tin nhắn: " + tin
                )
                st.write(ketqua.text)

        except Exception as e:
            st.error(f"Mã lỗi: {getattr(e, 'code', 'Không xác định')}")
    else:
        st.warning("Vui lòng nhập tin nhắn.")
