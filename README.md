# Todo Dashboard – Task Management Application

A full-stack Todo Management Application built using **Python, Flask, SQLite, HTML, CSS, and JavaScript**. It helps users organize daily tasks, manage priorities, track progress, and stay productive through an interactive dashboard.

## 🚀 Features

### Task Management
- Create new tasks with title, description, priority, category, due date, and status.
- View all tasks in an organized dashboard.
- Edit existing tasks.
- Delete tasks with confirmation.
- Mark tasks as completed or pending.

### Search, Filter & Sort
- Search tasks by title.
- Filter tasks by status, priority, and category.
- Sort tasks by creation date (newest first or oldest first).

### Dashboard & Progress Tracking
- Display total tasks.
- Track pending and completed tasks.
- Calculate task completion percentage.
- Display a dynamic progress bar.
- Show progress messages based on completion status.

### Additional Features
- Pagination API to retrieve tasks in smaller batches.
- Loading indicators during API operations.
- Form validation and error handling.
- Responsive user interface.
- SQLite database for persistent task storage.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | REST API development |
| SQLite | Database management |
| HTML5 | Application structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend functionality |
| Fetch API | Frontend-backend communication |
| Flask-CORS | Cross-origin resource sharing |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
todo_App/
│
├── backend/
│   ├── app.py
│   ├── database.py
│   └── todoApplication.db
│
├── frontend/
│   ├── todo_index.html
│   ├── todo_styles.css
│   └── todo_script.js
│
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project

```bash
cd todo_App
```

### 3. Install Dependencies

```bash
pip install Flask Flask-Cors
```

### 4. Run the Flask Backend

Navigate to the backend folder:

```bash
cd backend
```

Start the Flask application:

```bash
python app.py
```

The backend will run at:

```text
http://127.0.0.1:5000/
```

### 5. Run the Frontend

- Open the project in VS Code.
- Navigate to the `frontend` folder.
- Open `todo_index.html` using the Live Server extension.
- Start managing your tasks!

## 🔗 API Endpoints

Base URL: `http://127.0.0.1:5000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/todos/` | Retrieve all tasks |
| POST | `/todos/` | Create a new task |
| GET | `/todos/<id>` | Retrieve a task by ID |
| PUT | `/todos/<id>` | Update a task |
| PATCH | `/todos/<id>` | Partially update a task |
| DELETE | `/todos/<id>` | Delete a task |
| GET | `/todos/search?title=...` | Search tasks |
| GET | `/todos/filter?...` | Filter tasks |
| GET | `/todos/sort?order=DESC` | Sort tasks |
| GET | `/todos/paginate?page=1&limit=10` | Retrieve paginated tasks |

### Example API Request

**Create a Task**

```json
{
    "title": "Learn Flask",
    "description": "Practice REST API development",
    "priority": "High",
    "category": "Study",
    "status": "Pending",
    "due_date": "2026-12-20"
}
```

**Supported Values**

- Priority: `Low`, `Medium`, `High`
- Category: `Work`, `Personal`, `Study`
- Status: `Pending`, `Completed`

## 🗄️ Database

This project uses SQLite to store task information.

The `todos` table contains:

- `id` – Unique task identifier
- `title` – Task title
- `description` – Task description
- `priority` – Task priority
- `category` – Task category
- `status` – Task completion status
- `due_date` – Task deadline
- `created_at` – Task creation timestamp

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Building RESTful APIs using Flask.
- Implementing CRUD operations.
- Integrating frontend applications with backend APIs.
- Performing database operations using SQLite.
- Writing SQL queries for searching, filtering, sorting, and pagination.
- Handling asynchronous JavaScript operations using Fetch API.
- Managing application state and dynamically updating the DOM.
- Implementing form validation and error handling.

## 🔮 Future Improvements

- User authentication and individual task management.
- Overdue task notifications.
- Calendar-based task visualization.
- Deployment to a cloud hosting platform.

## 👩‍💻 Author

**Tabassum**

**CSE Graduate | Aspiring Software Developer**

Built as a hands-on full-stack development project to strengthen my skills in Python, Flask, SQL, JavaScript, and REST API development.

---

⭐ If you find this project useful, consider giving it a star!
