import streamlit as st
import json
import time
from datetime import datetime

st.set_page_config(page_title="Rona Friend Tool", layout="wide")

st.title("🚀 Rona Friend Tool")
st.subheader("Tự động kết bạn Zalo")

if "accounts" not in st.session_state:
    st.session_state.accounts = []

st.header("🔑 Đăng nhập Zalo")

acc_name = st.text_input("Tên tài khoản", "Zalo Account 1")
proxy = st.text_input("Proxy", "")
cookies_str = st.text_area("Dán Cookies JSON", height=200)

if st.button("Login Zalo", type="primary"):
    if cookies_str:
        try:
            cookies = json.loads(cookies_str)
            st.session_state.accounts.append({
                "name": acc_name,
                "cookies": cookies,
                "proxy": proxy,
                "status": "✅ Đã login"
            })
            st.success("Login OK!")
        except:
            st.error("Cookies sai!")
    else:
        st.warning("Dán cookies đi!")

st.subheader("📤 Kết bạn SDT")
uploaded = st.file_uploader("Upload TXT SDT", type="txt")
if uploaded:
    phones = [line.strip() for line in uploaded.getvalue().decode().splitlines() if line.strip()]
    st.success(f"Load {len(phones)} số")

    if st.button("🚀 Bắt đầu gửi lời mời", type="primary"):
        st.info("Đang gửi (test)...")
        for p in phones[:10]:
            st.write(f"Gửi đến {p}")
            time.sleep(1)
        st.success("Hoàn thành!")

st.caption("Tool test - Dùng cookies để login")
