# AI Study Assistant

## Overview

AI Study Assistant is a web-based application powered by Google's Gemini Large Language Model (LLM). It helps students understand concepts, summarize information, and learn difficult topics through AI-generated responses.

The application was built using Python, Flask, HTML, CSS, and the Gemini API, and is deployed online using Render.

---

## Features

### Explain Concept
Provides concise study-note style explanations for topics.

**Example**

Input:
```
What is a Linked List?
```

Output:
```
• Collection of nodes
• Each node stores data and a pointer
• Dynamic size
• Efficient insertion and deletion
```

---

### Summarize Text

Converts lengthy text into short and easy-to-read summaries.

**Example**

Input:
```
A long article or textbook passage
```

Output:
```
• Main idea
• Key point 1
• Key point 2
• Key point 3
```

---

### Explain Like I'm 5 (ELI5)

Explains complex topics using very simple language and relatable examples.

**Example**

Input:
```
What is gravity?
```

Output:
```
Gravity is like an invisible hand that pulls things down to the ground.
```

---

## Additional Features

- Web-based user interface
- Chat history tracking
- Clear history button
- Empty input validation
- Cloud deployment on Render

---

## Technologies Used

### Frontend
- HTML
- CSS

### Backend
- Python
- Flask

### AI Integration
- Google Gemini API

### Deployment
- Render

### Version Control
- Git
- GitHub

---

## Project Structure

```text
PROJECT-1
│
├── app.py
├── requirements.txt
├── .gitignore
├── templates
│   └── index.html
├── .env
└── README.md
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/mb10-design/ai-study-assistant.git
cd ai-study-assistant
```

### Create a Virtual Environment

Windows:

```bash
python -m venv .venv
```

Activate:

```bash
.venv\Scripts\Activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### Run the Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## Live Deployment

### Live Website

https://ai-study-assistant-p2e4.onrender.com

### GitHub Repository

https://github.com/mb10-design/ai-study-assistant

---

## Future Improvements

- Persistent chat history using SQLite
- User authentication
- Dark mode support
- Flashcard generation
- Quiz generation
- Study plan generator
- Improved UI/UX
- Markdown rendering support

---

## Learning Outcomes

This project helped develop skills in:

- Large Language Models (LLMs)
- API Integration
- Flask Web Development
- Environment Variables
- Virtual Environments
- Prompt Engineering
- Git & GitHub
- Cloud Deployment
- Full Stack Development Fundamentals

---

## Author

**Mahi Bajpai**

AI Study Assistant Project

Built using Flask and the Gemini API.
