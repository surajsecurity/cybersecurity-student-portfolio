# 🔐 Cybersecurity Student Portfolio

A professional and responsive personal portfolio website developed to showcase my profile, technical skills, projects, and journey as a Cybersecurity student.

This project demonstrates frontend development, Python backend programming, and Oracle database integration.

## 🚀 About the Project

The Cybersecurity Student Portfolio is a personal website designed to present my academic background, technical knowledge, skills, and projects in one place.

It includes a contact form that allows visitors to submit messages, which are processed using Python Flask and stored in an Oracle Database.

## 🛠️ Technologies Used

### Frontend
- HTML5 – Website structure
- CSS3 – Styling and responsive design
- JavaScript – Interactive functionality

### Backend
- Python 3.13 – Backend programming
- Flask – Python web framework

### Database
- Oracle Database 21c – Database management
- SQL – Database queries and operations
- Python-oracledb – Python and Oracle connectivity

### Development Tools
- Visual Studio Code
- Git
- GitHub
- SQL*Plus

## ✨ Features

- Professional personal portfolio
- About Me section
- Technical skills showcase
- Projects showcase
- Responsive website design
- Interactive user interface
- Contact form
- Python Flask backend integration
- Oracle database connectivity
- Contact message storage

## 📂 Project Structure

```text
cybersecurity-portfolio-flask/
│
├── app.py
├── database.py
├── database.sql
├── requirements.txt
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   └── index.html
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/cybersecurity-student-portfolio.git
```

### 2. Navigate to the Project Folder

```bash
cd cybersecurity-student-portfolio
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Oracle Database

- Install and configure Oracle Database 21c.
- Ensure the `XEPDB1` service is running.
- Configure the database connection credentials.
- Create the required database user and tables using the provided SQL scripts.

**Note:** Use your own database credentials. Never upload passwords or sensitive configuration details to GitHub.

### 7. Run the Application

```bash
python app.py
```

### 8. Open in Browser

```text
http://127.0.0.1:5000
```
