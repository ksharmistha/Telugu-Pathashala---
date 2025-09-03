import streamlit as st
import requests

# Swecha API base URL
BASE_URL = "https://corpus.swecha.org/api/v1/auth/login"

# Session state for authentication
if "is_authenticated" not in st.session_state:
    st.session_state.is_authenticated = False
if "token" not in st.session_state:
    st.session_state.token = None

st.title("🔐 Swecha Telugu Pathashala Login")

# If not logged in → show login form
if not st.session_state.is_authenticated:
    login_method = st.radio("Choose login method:", ["Password Login", "OTP Login"])

    if login_method == "Password Login":
        username = st.text_input("📛 Username or Phone Number")
        password = st.text_input("🔑 Password", type="password")

        if st.button("Login"):
            try:
                response = requests.post(
                    f"{BASE_URL}",
                    json={"username": username, "password": password},
                    timeout=10
                )
                data = response.json()
                if response.status_code == 200 and "token" in data:
                    st.session_state.is_authenticated = True
                    st.session_state.token = data["token"]
                    st.success("✅ Login successful!")
                else:
                    st.error(f"❌ {data.get('message', 'Login failed')}")
            except Exception as e:
                st.error(f"⚠️ Error: {e}")

    elif login_method == "OTP Login":
        phone = st.text_input("📱 Phone Number")

        if st.button("Send OTP"):
            try:
                response = requests.post(
                    f"{BASE_URL}/send-otp",
                    json={"phone": phone},
                    timeout=10
                )
                data = response.json()
                if response.status_code == 200:
                    st.success("📩 OTP sent successfully!")
                    otp = st.text_input("🔢 Enter OTP")

                    if st.button("Verify OTP"):
                        verify = requests.post(
                            f"{BASE_URL}/verify-otp",
                            json={"phone": phone, "otp": otp},
                            timeout=10
                        )
                        vdata = verify.json()
                        if verify.status_code == 200 and "token" in vdata:
                            st.session_state.is_authenticated = True
                            st.session_state.token = vdata["token"]
                            st.success("✅ OTP verified, logged in!")
                        else:
                            st.error("❌ Invalid OTP")
                else:
                    st.error("❌ Failed to send OTP")
            except Exception as e:
                st.error(f"⚠️ Error: {e}")

# If logged in → show rest of the app
if st.session_state.is_authenticated:
    st.sidebar.title("📌 Navigation")
    page = st.sidebar.radio("Go to:", ["🏠 Home", "💬 Chat with Assistant", "📖 Learn from Corpus"])

    if page == "🏠 Home":
        st.header("🏠 Welcome Home!")
        st.write("You are logged in with Swecha credentials.")

    elif page == "💬 Chat with Assistant":
        st.header("💬 Chat with AI Assistant")
        st.write("Here you can integrate chatbot functionality.")

    elif page == "📖 Learn from Corpus":
        st.header("📖 Learn from Swecha Corpus")
        text = st.text_area("Enter English text to translate into Telugu:")
        if st.button("Translate"):
            try:
                response = requests.get(
                    "https://libretranslate.de/translate",
                    params={"q": text, "source": "en", "target": "te"},
                    timeout=10
                )
                result = response.json()
                st.success(result["translatedText"])
            except Exception as e:
                st.error(f"⚠️ Translation failed: {e}")
