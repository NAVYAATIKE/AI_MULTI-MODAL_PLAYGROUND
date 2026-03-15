# 🤖 AI Multi-Model Playground

A web application that allows users to interact with multiple AI models and compare their responses in real time.
The system routes user prompts to different AI providers and displays the generated answers along with response time.

This project demonstrates the integration of modern AI APIs with scalable backend architecture and an interactive frontend interface.

---

## 🚀 Features

* Select AI model from a dropdown interface
* Generate responses from multiple AI providers
* Compare answers from different models
* Display response time for each model
* Modular backend architecture for easy model integration
* Interactive UI for prompt input and results visualization

---

## 🧠 Models Used

The application integrates the following AI models:

| Provider     | Model      |
| ------------ | ---------- |
| Groq         | Llama 3    |
| Gemini       | Gemini Pro |

---

## 🏗️ Project Architecture

```
ai-multimodel-playground
│
├── backend
│   ├── main.py
│   ├── services
│   │   ├── groq_service.py
│   │   ├── gemini_service.py
│
├── frontend
│   └── app.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Tech Stack

* Python
* FastAPI
* Streamlit
* REST APIs
* AI Model APIs

---

## 🔄 System Workflow

1. User enters a prompt in the Streamlit interface.
2. The selected model is sent to the FastAPI backend.
3. The backend routes the request to the appropriate AI service.
4. The model generates a response.
5. The response and response time are returned to the frontend.
6. Results are displayed to the user for comparison.

---

## 📊 Example Use Case

The user can select:

* Groq
* Gemini
* All models for comparison

If **All models** is selected, the system generates responses from all models and displays them side by side.

---

## 🛠️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/ai-multimodel-playground.git
cd ai-multimodel-playground
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Start the Backend Server

```bash
cd backend
uvicorn main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

---

### Start the Frontend

```bash
cd frontend
streamlit run app.py
```

The application will open automatically in your browser.

---

## 🔑 Environment Variables

Add your API keys inside the service files:

* Groq API Key
* Gemini API Key

These keys are required for generating responses from the models.

---

## 📸 Screenshots

----------------------------Backend---------------------------------------

![alt text](<Screenshot 2026-03-15 123254.png>)
![alt text](<Screenshot 2026-03-15 123325.png>)
![alt text](<Screenshot 2026-03-15 123340.png>)

----------------------------Frontend----------------------------------------

![alt text](<Screenshot 2026-03-15 123444.png>)
![alt text](<Screenshot 2026-03-15 123707.png>)
![alt text](<Screenshot 2026-03-15 123716.png>)
![alt text](<Screenshot 2026-03-15 123844.png>)
![alt text](<Screenshot 2026-03-15 123853.png>)
![alt text](<Screenshot 2026-03-15 123901.png>)


## 🌟 Future Improvements

* Add more AI models
* Implement parallel model execution
* Display response latency comparison charts
* Deploy the application to cloud platforms
* Add conversation history

---

## 📚 Learning Outcomes

This project demonstrates:

* Building scalable AI applications
* API integration with multiple AI providers
* Backend routing using FastAPI
* Interactive AI interfaces with Streamlit
* Real-time model comparison systems

---

## 👨‍💻 Author

NAVYA ATIKE

---

## 📄 License

This project is licensed under the MIT License.
