# CodeAlpha_ConnectHub

A modern, responsive social media web application built with Django, featuring a premium "Apple-level" minimalist glassmorphism design. 

## Features
- **Premium UI/UX:** Built from the ground up with custom CSS to deliver a sleek dark mode, hyper-clean glassmorphism, and butter-smooth micro-animations.
- **Authentication:** Secure user signup and login flows with error handling and field retention.
- **Multimedia Posts:** Seamlessly create text and image posts.
- **Dynamic Feed:** View posts from all users in a chronological, fully responsive feed layout.
- **Personal Profiles:** Dedicated profile pages displaying user stats, bios, and post history.

## Tech Stack
- **Backend:** Python, Django, SQLite
- **Frontend:** HTML5, Vanilla CSS3 (Custom Glassmorphism UI), Vanilla JavaScript
- **Media Handling:** Pillow

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/CodeAlpha_ConnectHub.git
   cd CodeAlpha_ConnectHub
   ```

2. **Set up a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django pillow
   ```

4. **Run database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```
   Access the app at `http://127.0.0.1:8000`
