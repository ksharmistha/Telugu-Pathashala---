from fastapi import FastAPI
from pydantic import BaseModel
import requests

# ------------------------
# App Initialization
# ------------------------
app = FastAPI(title="Telugu Pathashala Backend")

# ------------------------
# API URLs 
# ------------------------
SWECHA_BASE_URL = "https://api.corpus.swecha.org/docs/api/v1/auth"   # Replace with real Swecha API
SWECHA_LOGIN_URL = "https://api.corpus.swecha.org/login"
SWECHA_SEND_OTP_URL = "https://api.corpus.swecha.org/login/send-otp"
SWECHA_VERIFY_OTP_URL = "https://api.corpus.swecha.org/login/verify-otp"
SWECHA_RESEND_OTP_URL = "https://api.corpus.swecha.org/docs/login/resend-otp"

# Hugging Face English → Telugu Translation API
TRANSLATE_URL = "https://api-inference.huggingface.co/models/Helsinki-NLP/opus-mt-en-te"
HF_API_KEY = "YOUR_HF_API_KEY"  # Put your Hugging Face API key here
HEADERS = {"Authorization": f"Bearer {HF_API_KEY}"}

# ------------------------
# Request Models
# ------------------------
class LoginRequest(BaseModel):
    username: str
    password: str

class OTPRequest(BaseModel):
    phone: str

class VerifyOTPRequest(BaseModel):
    phone: str
    otp: str

class TranslateRequest(BaseModel):
    text: str

# ------------------------
# Real Login (Swecha API)
# ------------------------
@app.post("/login")
def login_user(request: LoginRequest):
    try:
        response = requests.post(
            SWECHA_LOGIN_URL,
            json={"username": request.username, "password": request.password}
        )
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ------------------------
# Dummy Login (For Testing)
# ------------------------
@app.post("/login-test")
def login_user_test(request: LoginRequest):
    if request.username == "testuser" and request.password == "test123":
        return {"status": "success", "token": "dummy-token-123"}
    else:
        return {"status": "error", "message": "Invalid credentials"}

# ------------------------
# OTP APIs
# ------------------------
@app.post("/send-otp")
def send_otp(request: OTPRequest):
    try:
        response = requests.post(SWECHA_SEND_OTP_URL, json={"phone": request.phone})
        return response.json()
    except Exception as e:
        return {"error": str(e)}

@app.post("/verify-otp")
def verify_otp(request: VerifyOTPRequest):
    try:
        response = requests.post(
            SWECHA_VERIFY_OTP_URL,
            json={"phone": request.phone, "otp": request.otp}
        )
        return response.json()
    except Exception as e:
        return {"error": str(e)}

@app.post("/resend-otp")
def resend_otp(request: OTPRequest):
    try:
        response = requests.post(SWECHA_RESEND_OTP_URL, json={"phone": request.phone})
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ------------------------
# English → Telugu Translator
# ------------------------
@app.post("/translate")
def translate_text(request: TranslateRequest):
    try:
        response = requests.post(
            TRANSLATE_URL,
            headers=HEADERS,
            json={"inputs": request.text}
        )
        return response.json()
    except Exception as e:
        return {"error": str(e)}