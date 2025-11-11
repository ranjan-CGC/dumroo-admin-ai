# 🎓 Dumroo Admin AI Query Tool

This is a simple AI-powered dashboard that allows **school admins** to ask questions about student performance and homework in **plain English**.

Built with **Streamlit**, **LangChain**, and **OpenAI API**, it automatically interprets natural language queries and fetches filtered results — respecting admin-level access scopes.

---

## ⚙️ Tech Stack
- Python
- Streamlit
- Pandas
- LangChain
- OpenAI API

---

## 🧠 Features
✅ Ask questions in plain English  
✅ AI parses and runs the query using LangChain  
✅ View only the data within your grade/class/region (access control)  
✅ Easy to deploy and extend

---

## 🧩 Dataset Example

| student_name | grade | class | region | homework_submitted | quiz_score | quiz_date |
|---------------|--------|--------|---------|--------------------|-------------|------------|
| Aarav Sharma  | 8 | A | North | Yes | 85 | 2025-11-05 |
| Diya Patel    | 8 | A | North | No | 0 | 2025-11-05 |

---

## 🚀 Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/dumroo-admin-ai.git
cd dumroo-admin-ai
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate       # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Add Your OpenAI Key
- Copy `.env.example` → `.env`
- Add your API key inside `.env`

### 5️⃣ Run the App
```bash
streamlit run app.py
```

---

## 💬 Example Queries

| Example Query | What It Does |
|----------------|--------------|
| "Which students haven’t submitted their homework yet?" | Lists unsubmitted students in your class |
| "Show quiz scores above 80" | Filters by high-performing students |
| "List all quizzes after November 6th" | Filters based on quiz date |

---

## 🛡️ Access Control Example
Admins only see data for:
- Their **assigned grade**,  
- Their **class**, and  
- Their **region**.

Example:
```python
admin_context = {"grade": 8, "class": "A", "region": "North"}
```
This admin only sees students from **Grade 8, Class A, North region**.

---

## 🧑‍💻 Author
**Ranjan Singla**  
Assignment submitted to **HR (Dumroo Project)**
