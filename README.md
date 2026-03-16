# 🤖 HuggingFace Chatbot (Streamlit + LangChain)

A simple AI chatbot built using **Streamlit**, **LangChain**, and **HuggingFace models**.  
This project provides an interactive chat interface that connects to HuggingFace LLMs through LangChain.

---

## 🚀 Features

- ChatGPT-style **Streamlit UI**
- **LangChain integration** for LLM interaction
- Uses **HuggingFace models**
- Maintains **chat history**
- Adjustable **temperature and token settings**
- Lightweight and easy to run

---

## 🛠 Tech Stack

- Python
- Streamlit
- LangChain
- HuggingFace Hub
- python-dotenv

---

genai-chatbot/
│
├── chatbot.py # Streamlit chatbot UI
├── .env # HuggingFace API token
├── requirements.txt
└── README.md


---

## ⚙️ Installation

### 1️⃣ Clone the repository


git clone https://github.com/yourusername/huggingface-chatbot.git

cd huggingface-chatbot


---

### 2️⃣ Create a virtual environment


python -m venv venv


Activate it:

**Windows**


venv\Scripts\activate


**Mac/Linux**


source venv/bin/activate


---

### 3️⃣ Install dependencies


pip install streamlit langchain langchain-huggingface python-dotenv


---

## 🔑 Environment Variables

Create a `.env` file in the root directory.


HF_TOKEN=your_huggingface_token


Generate a token from:

https://huggingface.co/settings/tokens

Make sure the token has **Inference permissions**.

---

## ▶️ Run the Application


streamlit run chatbot.py


Then open in browser:


http://localhost:8501


---

## 💬 Example


You: What is Jujutsu Kaisen?

Chatbot: Jujutsu Kaisen is a popular Japanese manga and anime series...


---

## 🧠 Model Used


Qwen/Qwen3-Coder-Next


---

## 📌 Future Improvements

- Streaming responses
- RAG-based document chatbot
- Persistent memory
- Local model support
- Better UI design

---


## 📂 Project Structure
