import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Medilink [BETA]", page_icon="🩺", layout="wide")

# Ép nền ngoài của Streamlit sang màu xanh đen dịu mắt, đồng bộ với khung trong
st.markdown("""
    <style>
        .stApp {
            background-color: #0e151a;
            color: #e2e8f0;
        }
    </style>
""", unsafe_allow_html=True)

st.title("Medilink 🩺 `[BETA]`")
st.warning("⚠️ **Phiên bản thử nghiệm (Beta):** Hệ thống đang trong quá trình hoàn thiện tính năng. Dữ liệu và trải nghiệm có thể được cập nhật liên tục.")

# Đọc file HTML và ép sang giao diện tối dịu (Dark Theme)
with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

# Tự động bật chế độ tối và làm dịu độ tương phản cho file HTML
dark_theme_override = """
<style>
    :root {
        --bg: #111920 !important;   /* Nền chính xanh đen dịu mắt */
        --sf: #1a242d !important;   /* Nền các thẻ/khung nổi nhẹ */
        --tx: #e2e8f0 !important;   /* Chữ trắng xám không gây chói */
        --mu: #94a3b8 !important;   /* Chữ phụ xám nhạt */
        --bd: #2a3744 !important;   /* Đường viền mờ tinh tế */
        --ac: #14b8a6 !important;   /* Màu nhấn xanh ngọc y tế */
    }
    body {
        background-color: #111920 !important;
        color: #e2e8f0 !important;
    }
</style>
"""

components.html(dark_theme_override + html_code, height=1000, scrolling=True)
