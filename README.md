# Django Text Analyzer 📝

A simple Text Analyzer web application built using **Python and Django**. This project allows users to analyze and modify text using different text-processing features.

## 🚀 Features

- **Remove Punctuation:** Removes punctuation marks from the text.
- **UPPERCASE:** Converts all text into uppercase.
- **New Line Remover:** Removes newline characters.
- **Extra Space Remover:** Removes extra spaces from the text.
- **Character Counter:** Counts the characters in the entered text, excluding spaces.

## 🛠️ Technologies Used

- Python
- Django
- HTML
- CSS
- Bootstrap

## 📂 Project Structure

```text
my_website/
│
├── manage.py
├── db.sqlite3
│
├── my_website/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   └── ...
│
└── templates/
    ├── index.html
    ├── analyze.html
    ├── index2.html
    └── analyze2.html
```

## ⚙️ Installation and Setup

1. Clone this repository:

   ```bash
   git clone https://github.com/majiddevv/Django-First-Project.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Django-First-Project
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment:

   **Windows:**
   ```bash
   venv\Scripts\activate
   ```

5. Install Django:

   ```bash
   pip install django
   ```

6. Run database migrations:

   ```bash
   python manage.py migrate
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

8. Open your browser and visit:

   http://127.0.0.1:8000/

## 🎯 Learning Objectives

This project was created to practice and understand:

- Django project structure
- Django views and URL routing
- HTML forms and GET requests
- Handling user input in Django
- Passing data from views to templates
- Basic text processing using Python

## 👨‍💻 Author

**Majid**

GitHub: [@majiddevv](https://github.com/majiddevv)

---

⭐ If you find this project useful, feel free to star the repository!
