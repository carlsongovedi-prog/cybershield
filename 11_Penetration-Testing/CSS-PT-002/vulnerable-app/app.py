import os
import sqlite3

from markupsafe import escape
from flask import (
    Flask,
    request,
    jsonify,
    Response,
    session
)
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

app = Flask(__name__)

# Session security configuration
app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY")

if not app.config["SECRET_KEY"]:
   raise RuntimeError("FLASK_SECRET_KEY environment variable is not set")

# Cookie security settings
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

#Local HTTP lab only. Enable True when depolyed over HTTPS
app.config["SESSION_COOKIE_SECURE"] = False


@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "object-src 'none'; "
        "frame-ancestors 'self'; "
        "base-uri 'self'"
    )
    response.headers["Referrer-Policy"] = (
        "strict-origin-when-cross-origin"
    )
    response.headers["Permissions-Policy"] = (
        "camera=(), microphone=(), geolocation=()"
    )

    return response

# Separate database preserves the original vulnerable database.
DATABASE = "training-secure.db"


def initialize_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )
    """)

    count = connection.execute(
        "SELECT COUNT(*) FROM users"
    ).fetchone()[0]

    if count == 0:
        users = [
            ("alice", generate_password_hash("password123")),
            ("bob", generate_password_hash("summer2026"))
        ]

        connection.executemany(
            """
            INSERT INTO users (username, password_hash)
            VALUES (?, ?)
            """,
            users
        )

    connection.commit()
    connection.close()


@app.get("/")
def home():
    return jsonify(
        project="CSS-PT-002",
        application="Secure Training Web Application",
        status="running"
    )


@app.post("/login")
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    connection = sqlite3.connect(DATABASE)

    try:
        # SECURE: Parameterized SQL query
        result = connection.execute(
            """
            SELECT id, username, password_hash
            FROM users
            WHERE username = ?
            """,
            (username,)
        ).fetchone()

    except sqlite3.Error:
        connection.close()
        return jsonify(error="Authentication service unavailable"), 500

    connection.close()

    if result and check_password_hash(result[2], password):
        # Clear any previous session data.
        session.clear()

        # Establish the authenticated user's session.
        session["user_id"] = result[0]
        session["username"] = result[1]

        return jsonify(
            message="Login successful",
            user_id=result[0],
            username=result[1]
        )

    return jsonify(error="Invalid username or password"), 401

@app.get("/search")
def search():
    query = request.args.get("q", "")

    # INTENTIONALLY VULNERABLE:
    # User input is inserted directly into HTML.
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>CSS-PT-002 Search</title>
    </head>
    <body>
        <h1>Search Results</h1>
        <p> You searched for: {query}</p>
    </body>
    """

    return Response(html, content_type="text/html")
@app.get("/search-secure")
def search_secure():
    query = request.args.get("q", "")

    # SECURE: Escape untrusted input before inserting it into HTML
    safe_query = escape(query)

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>CSS-PT-002 Secure Search</title>
    </head>
    <body>
        <h1>Search Results</h1>
        <p>You searched for: {safe_query}</p>
    </body>
    </html>
    """

    return Response(html, content_type="text/html")


@app.get("/documents/<int:document_id>")
def get_document(document_id):
    # Intentionally vulnerable:
    # No ownership check is performed.
    connection = sqlite3.connect(DATABASE)

    document = connection.execute(
        """
        SELECT id, owner_id, title, content
        FROM documents
        WHERE id = ?
        """,
        (document_id,)
    ).fetchone()

    connection.close()

    if document is None:
        return jsonify(error="Document not found"), 404


    return jsonify(
        document_id=document[0],
        owner_id=document[1],
        title=document[2],
        content=document[3]
    )

@app.get("/documents-secure/<int:document_id>")
def get_document_secure(document_id):
    # LAB ONLY: Simulate authenticated identity.
    user_id = request.headers.get("X-Test-User-ID", type=int)

    if user_id is None:
        return jsonify(error="Authentication required"), 401

    connection = sqlite3.connect(DATABASE)

    # SECURE: Retrieve the document only if it belongs to this user.
    document = connection.execute(
        """
        SELECT id, owner_id, title, content
        FROM documents
        WHERE id = ? AND owner_id = ?
        """,
        (document_id, user_id)
    ).fetchone()

    connection.close()

    if document is None:
        return jsonify(error="Document not found or access denied"), 403

    return jsonify(
        document_id=document[0],
        owner_id=document[1],
        title=document[2],
        content=document[3]
    )
@app.get("/documents-session/<int:document_id>")
def get_document_session(document_id):
    # Get authenticated identity from the Flask session.
    user_id = session.get("user_id")

    if user_id is None:
        return jsonify(error="Authentication required"), 401

    connection = sqlite3.connect(DATABASE)

    # Enforce document ownership using the authenticated session.
    document = connection.execute(
        """
        SELECT id, owner_id, title, content
        FROM documents
        WHERE id = ? AND owner_id = ?
        """,
        (document_id, user_id)
    ).fetchone()

    connection.close()

    if document is None:
        return jsonify(error="Document not found or access denied"), 403

    return jsonify(
        document_id=document[0],
        owner_id=document[1],
        title=document[2],
        content=document[3]
    )


if __name__ == "__main__":
    initialize_database()

    app.run(
        host="127.0.0.1",
        port=5002,
        debug=False
    )

