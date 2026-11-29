import streamlit as st
import streamlit.components.v1 as components

# Cài đặt hiển thị rộng toàn màn hình và tiêu đề tab trình duyệt
st.set_page_config(page_title="Medilink [BETA]", page_icon="🩺", layout="wide")

# 1. Giữ lại tiêu đề và khung cảnh báo Beta ở đầu trang
st.title("Medilink 🩺 `[BETA]`")
st.warning("⚠️ **Phiên bản thử nghiệm (Beta):** Hệ thống đang trong quá trình hoàn thiện tính năng. Dữ liệu và trải nghiệm có thể được cập nhật liên tục.")

# 2. Đọc và hiển thị toàn bộ giao diện từ file index.html ở bên dưới
with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

components.html(html_code, height=1000, scrolling=True)
