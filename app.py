from flask import Flask, jsonify, request
from database import create_table, get_db_connection
from datetime import datetime
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

# Initialize db table
create_table()

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Todo Application Backend Running!"
    })

@app.route("/todos/", methods=["POST"])
def add_todo():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request data"}), 400

    if not data:
        return jsonify({"error": "The provided data is invalid"}), 400

    title = data.get("title")
    priority = data.get("priority")
    category = data.get("category")
    status = data.get("status")
    description = data.get("description")
    due_date = data.get("due_date")


    if not isinstance(title, str):
        return jsonify({"error": "The provided title is invalid"}), 400

    if not isinstance(priority, str):
        return jsonify({"error": "The provided priority is invalid"}), 400

    if not isinstance(category, str):
        return jsonify({"error": "The provided category is invalid"}), 400

    if not isinstance(status, str):
        return jsonify({"error": "The provided status is invalid"}), 400
    
    if description is not None and not isinstance(description, str):
        return jsonify({"error": "The provided description must be string"}), 400

    if due_date is not None and not isinstance(due_date, str):
        return jsonify({"error": "The provided due_date is invalid"}), 400
    if due_date is not None:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            return jsonify({
                "error": "Due date must be in YYYY-MM-DD format"
            }), 400

    if not title.strip():
        return jsonify({"error": "The title is required"}), 400

    title = title.strip()

    priority = priority.strip().capitalize()
    category = category.strip().capitalize()
    status = status.strip().capitalize()

    allowed_priorities = ["Low", "Medium", "High"]
    allowed_statuses = ["Pending", "Completed"]
    allowed_categories = ["Work", "Personal", "Study"]

    if status not in allowed_statuses:
        return jsonify({"error": "status must be pending or completed"}), 400

    if category not in allowed_categories:
        return jsonify({"error": "the category must be work or personal or study"}), 400
    
    if priority not in allowed_priorities:
        return jsonify({"error": "priority must be Low, Medium or High"}), 400
    
    connection = None
    try:
        connection = get_db_connection()

        cursor = connection.execute("""INSERT INTO todos (title, description, priority, category, status, due_date)
            VALUES (?, ?, ?, ?, ?, ?)""", (title, description, priority, category, status, due_date))
        

        connection.commit()
        todo_id = cursor.lastrowid
        return jsonify({
            "message": "Todo created successfully",
            "todo_id": todo_id
        }), 201
    except Exception as e:
        if connection is not None:
            connection.rollback()
        print("Changes cancelled:", e)
        return jsonify({"Error": "Something went wrong"}), 500
    
    finally:
        if connection is not None:
            connection.close()


@app.route("/todos/", methods=["GET"])
def get_todo():
    connection = get_db_connection()
    cursor = connection.execute("""
        SELECT * FROM todos;
    """)
    todos = cursor.fetchall()
    todo_list = []
    for todo in todos:
        todo_list.append(dict(todo))
    connection.close()
    return jsonify(todo_list)

@app.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo_with_id(todo_id):
    connection = get_db_connection()
    cursor = connection.execute("""
        SELECT * FROM todos
        WHERE id = ?
    """, (todo_id, ))
    todo = cursor.fetchone()
    connection.close()
    if todo is None:
        return jsonify({"error": "the todo is invalid"}), 404
    return jsonify(dict(todo)), 200

@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    data = request.get_json()

    title = data.get("title")
    description = data.get("description")
    priority = data.get("priority")
    category = data.get("category")
    status = data.get("status")
    due_date = data.get("due_date")

    connection = get_db_connection()

    get_todo = connection.execute("SELECT * FROM todos WHERE id = ?", (todo_id, ))
    todo = get_todo.fetchone()

    if todo is None:
        connection.close()
        return jsonify({"error": "the todo not found"}), 404
    

    connection.execute("""UPDATE todos
        SET title = ?, description = ?, priority = ?,
        category = ?, status = ?, due_date = ?
        WHERE id = ?""", (title, description, priority, category, status, due_date, todo_id))
    
    connection.commit()
    connection.close()

    return jsonify({"message": "Todo Updated successfully",
    "todo_id": todo_id}), 200

@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    connection = get_db_connection()
    cursor = connection.execute("""
        SELECT * FROM todos WHERE id = ?
    """, (todo_id,))
    todo = cursor.fetchone()
    if todo is None:
        connection.close()
        return jsonify({"error": "todo is not found"}), 404
    connection.execute("""DELETE FROM todos WHERE id = ?
    """, (todo_id,))
    connection.commit()
    connection.close()
    return jsonify({"message": "Todo deleted successfully"}), 200

@app.route("/todos/search", methods=["GET"])
def search_todo():
    search_q = request.args.get("title")
    if not search_q:
        return jsonify({"error": "Search title is required"}), 400
    connection = get_db_connection()
    cursor = connection.execute("""
        SELECT * FROM todos 
        WHERE title LIKE ?""", (f"%{search_q}%",))
    todos = cursor.fetchall()
    todo_list = []
    for todo in todos:
        todo_list.append(dict(todo))
    connection.close()
    return jsonify(todo_list), 200
    
@app.route("/todos/filter", methods=["GET"])
def filter_todo():
    status = request.args.get("status")
    priority = request.args.get("priority")
    category = request.args.get("category")

    conditions = []
    values = []

    if status:
        conditions.append("status = ?")
        values.append(status)
    if priority:
        conditions.append("priority = ?")
        values.append(priority)
    if category:
        conditions.append("category = ?")
        values.append(category)

    query = "SELECT * FROM todos"

    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    
    connection = get_db_connection()
    cursor = connection.execute(query, values)
    todos = cursor.fetchall()
    todo_list = []
    for todo in todos:
        todo_list.append(dict(todo))
    connection.close()
    return jsonify(todo_list), 200

@app.route("/todos/sort", methods=["GET"])
def sort_todo():
    order = request.args.get("order")
    if not order:
        return jsonify({"error": "Order is required"}), 400
    order = order.upper()
    allowed_order = ["ASC", "DESC"]
    if order not in allowed_order:
        return jsonify({"error": "Invalid order value"}), 400
    connection = get_db_connection()
    try:
        query = f"""SELECT * FROM todos ORDER BY created_at {order}"""
        cursor = connection.execute(query)
        todos = cursor.fetchall()
        todo_list = [dict(todo) for todo in todos]
        return jsonify(todo_list), 200
    finally:
        connection.close()

@app.route("/todos/paginate", methods=["GET"])
def paginate_todo():
    page = request.args.get("page")
    limit = request.args.get("limit")
    if not page:
        return jsonify({"error": "page is required"}), 400
    if not limit:
        return jsonify({"error": "limit is required"}), 400
    try:
        page = int(page)
        limit = int(limit)
    except ValueError:
        return jsonify({"error": "page and limit must be integers"}), 400
    if page < 1 or limit < 1:
        return jsonify({"error": "page and limit must be positive"}), 400
    # calculate offset
    offset = (page - 1) * limit

    connection = get_db_connection()
    try:
        query = f"""SELECT * FROM todos LIMIT ? OFFSET ?"""
        cursor = connection.execute(query, (limit, offset))
        todos = cursor.fetchall()
        todo_list = [dict(todo) for todo in todos]
        return jsonify(todo_list), 200
    finally:
        connection.close()


@app.route("/todos/<int:todo_id>", methods=["PATCH"])
def patch_todo(todo_id):
    data = request.get_json()

    # 1. Validate JSON data
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Request body must contain valid JSON data"}), 400

    # 2. Allowed fields
    allowed_fields = [
        "title", "description", "priority",
        "category", "status", "due_date"
    ]

    # 3. Reject unsupported fields
    for field in data:
        if field not in allowed_fields:
            return jsonify({"error": f"Invalid field: {field}"}), 400

    # 4. Validate and prepare values
    updates = []
    values = []

    for field, value in data.items():

        if field in ["title", "priority", "category", "status"]:
            if not isinstance(value, str) or not value.strip():
                return jsonify({"error": f"{field} must be a non-empty string"}), 400

            value = value.strip()

        if field == "description":
            if value is not None and not isinstance(value, str):
                return jsonify({"error": "description must be a string"}), 400

        if field == "due_date":
            if value is not None:
                if not isinstance(value, str):
                    return jsonify({"error": "due_date must be a string"}), 400

                try:
                    datetime.strptime(value, "%Y-%m-%d")
                except ValueError:
                    return jsonify({"error": "Invalid date format. Use YYYY-MM-DD"}), 400

        if field == "priority":
            value = value.capitalize()
            if value not in ["Low", "Medium", "High"]:
                return jsonify({"error": "Invalid priority"}), 400

        if field == "category":
            value = value.capitalize()
            if value not in ["Work", "Personal", "Study"]:
                return jsonify({"error": "Invalid category"}), 400

        if field == "status":
            value = value.capitalize()
            if value not in ["Pending", "Completed"]:
                return jsonify({"error": "Invalid status"}), 400

        # Add only the provided fields
        updates.append(f"{field} = ?")
        values.append(value)

    # 5. Connect to database
    connection = get_db_connection()

    try:
        # 6. Check whether todo exists
        todo = connection.execute(
            "SELECT * FROM todos WHERE id = ?",
            (todo_id,)
        ).fetchone()

        if todo is None:
            return jsonify({"error": "Todo not found"}), 404

        # 7. Build dynamic UPDATE query
        query = f"""
            UPDATE todos
            SET {", ".join(updates)}
            WHERE id = ?
        """

        values.append(todo_id)

        connection.execute(query, values)
        connection.commit()

        return jsonify({
            "message": "Todo updated successfully",
            "todo_id": todo_id
        }), 200

    except Exception as e:
        connection.rollback()
        print("Database error:", e)
        return jsonify({"error": "Something went wrong"}), 500

    finally:
        connection.close()




if __name__ == "__main__":
    app.run(debug=True)
