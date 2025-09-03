import streamlit as st
import requests

# ---------------- CONFIG ----------------
BACKEND_URL = "http://127.0.0.1:8000"   # local backend
# If you deploy backend, change this to your server URL
# Example: "https://your-backend.onrender.com"
# ----------------------------------------

# Swecha API endpoints
BASE_URL = "https://corpus.swecha.org/api/v1/auth"
SEND_OTP_URL = f"{BASE_URL}/login/send-otp"
VERIFY_OTP_URL = f"{BASE_URL}/login/verify-otp"
RESEND_OTP_URL = f"{BASE_URL}/login/resend-otp"

# Page config
st.set_page_config(page_title="Telugu Pathashala - తెలుగు పాఠశాల", page_icon="🪷")

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "token" not in st.session_state:
    st.session_state.token = None
if "otp_sent" not in st.session_state:
    st.session_state.otp_sent = False
if "username" not in st.session_state:
    st.session_state.username = ""


# ---------------- LOGIN FLOW ----------------
if not st.session_state.logged_in:

    st.title("🔑 Login to Telugu Pathashala")
    st.markdown("Please login using your Swecha Corpus credentials.")

    # Login method selection
    login_method = st.radio("Choose login method:", ["Username/Phone + Password", "OTP Login"])

    if login_method == "Username/Phone + Password":
        username_or_phone = st.text_input(" Username or  Phone Number")
        password = st.text_input("🔒 Password", type="password")

        if st.button("Login"):
            if not username_or_phone or not password:
                st.warning("⚠️ Please enter both username/phone and password")
            else:
                with st.spinner("Authenticating..."):
                    try:
                        response = requests.post(
                            "http://127.0.0.1:8000/login",
                            json={"username": username_or_phone, "password": password}
                        )
                        data = response.json()
                        if data.get("success"):
                            st.session_state.logged_in = True
                            st.session_state.token = data["data"].get("token")
                            st.success("✅ Login successful!")
                        else:
                            st.error("❌ Login failed: " + data.get("error", "Unknown error"))
                    except Exception as e:
                        st.error(f"⚠️ Backend not reachable: {str(e)}")

    elif login_method == "OTP Login":
        phone_or_email = st.text_input("📱 Phone Number or 📧 Gmail")

        if st.button("Send OTP"):
            if not phone_or_email:
                st.warning("⚠️ Please enter your phone number or Gmail to receive OTP")
            else:
                with st.spinner("Sending OTP..."):
                    try:
                        response = requests.post(
                            "http://127.0.0.1:8000/send-otp",
                            json={"username": phone_or_email}
                        )
                        data = response.json()
                        if data.get("success"):
                            st.success("📩 OTP sent successfully!")
                            st.session_state.otp_pending = True
                            st.session_state.temp_user = phone_or_email
                        else:
                            st.error("❌ Failed to send OTP: " + data.get("error", "Unknown error"))
                    except Exception as e:
                        st.error(f"⚠️ Backend not reachable: {str(e)}")

        # OTP verification
        if st.session_state.get("otp_pending", False):
            otp = st.text_input("🔑 Enter OTP")
            if st.button("Verify OTP"):
                if not otp:
                    st.warning("⚠️ Please enter the OTP")
                else:
                    with st.spinner("Verifying OTP..."):
                        try:
                            response = requests.post(
                                "http://127.0.0.1:8000/verify-otp",
                                json={"username": st.session_state.temp_user, "otp": otp}
                            )
                            data = response.json()
                            if data.get("success"):
                                st.session_state.logged_in = True
                                st.session_state.token = data["data"].get("token")
                                st.success("✅ OTP verified! Login successful!")
                                st.session_state.otp_pending = False
                            else:
                                st.error("❌ OTP verification failed: " + data.get("error", "Unknown error"))
                        except Exception as e:
                            st.error(f"⚠️ Backend not reachable: {str(e)}")



# ---------------- MAIN APP (AFTER LOGIN) ----------------
else:
    # Sidebar Navigation
    st.sidebar.title("📌 Navigation")
    page = st.sidebar.radio(
        "Go to:", ["🏠 Home", "💬 Chat with Assistant", "📖 Learn from Corpus", "🚪 Logout"]
    )

    # Logout option
    if page == "🚪 Logout":
        st.session_state.logged_in = False
        st.session_state.token = None
        st.session_state.otp_sent = False
        st.session_state.username = ""
        st.success("👋 You have been logged out.")
        st.rerun()


    # HOME PAGE
    if page == "🏠 Home":
        st.title("📘 Telugu Pathashala - తెలుగు పాఠశాల")
        st.markdown("""
        ### 👋 Welcome!
        **🪷Telugu Pathashala**   
                   **Telugu Pathashala - తెలుగు పాఠశాల** is your personal AI tutor and learning companion for the Telugu language.**.  
        
        💡 Features:  
        - 💬 Chat with AI in Telugu  
        - 🌐 Translate between Telugu ↔ English  
        - 📖 Learn through examples & stories  
        
        ---
        🎯 Our Goal:  
        To make **Telugu learning fun and accessible** for students, beginners, and enthusiasts. 
        """)

    # CHAT PAGE
    elif page == "💬 Chat with Assistant":
        st.title("💬 Chat with AI Assistant")
        query = st.text_input("Ask me anything in Telugu:")

        if st.button("Ask"):
            if not query:
                st.warning("⚠️ Please enter a question.")
            else:
                with st.spinner("Thinking..."):
                    st.success(f"🤖 AI says: '{query}' (response placeholder)")

    # CORPUS LEARNING PAGE
    elif page == "📖 Learn from Corpus":
        st.title("📖 Learn from Swecha Corpus")
        st.markdown("Here you can access study material directly from the Swecha Corpus API.")