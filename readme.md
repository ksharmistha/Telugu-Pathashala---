# 🪷 Telugu Pathashala – తెలుగు పాఠశాల

**Telugu Pathashala (తెలుగు పాఠశాల)** is an **open-source AI-powered study companion** built using **Streamlit** and **open-source LLMs**.  
It helps students learn and understand difficult subjects in **simple Telugu (with English mix)**.  

---

## ✨ Features
- 🏠 **Home Page** – Introduction to Telugu Pathashala.  
- 💬 **Chat with Assistant** – Ask questions in Telugu/English and get clear answers.  
- ℹ️ **About Page** – Information about the project.  
- 🔤 Supports **Telugu + English mix** for better clarity.  
- 🎓 Designed for **students who prefer learning in Telugu**.  

---

## 🛠️ Tech Stack
- [Streamlit](https://streamlit.io/) – For frontend & backend web app.  
- [Swecha Corpus API](https://api.corpus.swecha.org/)-for login & otp generation
- [Hugging Face Inference API](https://huggingface.co/inference-api) – For connecting to open-source LLMs.  
- [Python](https://www.python.org/) – Programming language. 
 

---

## 🚀 Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/ksharmisth/telugu-pathashala.git
   cd telugu-pathashala
   ```
2. **Create Virtual Environment**
    ```bash
    python -m venv venv
    source venv/bin/activate      # On Mac/Linux
    venv\Scripts\activate         # On Windows
     ```
3. **Install Dependencies**
      ```bash
      pip install -r requirements.txt
      ```

4. **Add Hugging Face API Key**
     Get a free token from Hugging Face
     Open app.py and replace:
     ```python
     headers = {"Authorization": "Bearer YOUR_HF_API_KEY"}
     ```
5. **Run the App**
     ```bash
     streamlit run app.py
     ```

## 👩‍🎓 Author

Telugu Pathashala – తెలుగు పాఠశాల was developed as part of an open-source learning initiative for Indic language AI assistants.
    

  