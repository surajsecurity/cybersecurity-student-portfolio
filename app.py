import os
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "local-dev-key-change-before-deployment"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/contact", methods=["POST"])
def contact():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if (
        not name
        or len(name) > 100
        or not email
        or len(email) > 255
        or not message
        or len(message) > 2000
        or "@" not in email
    ):
        flash("Please enter valid details and try again.", "error")
        return redirect(url_for("home") + "#contact")

    conn = None
    cursor = None

    try:
        # Import Oracle driver only when the contact form is submitted.
        from database import get_connection

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO messages (name, email, message)
            VALUES (:name, :email, :message)
            """,
            {
                "name": name,
                "email": email,
                "message": message
            }
        )

        conn.commit()

        flash(
            "Your message was saved successfully. Thank you!",
            "success"
        )

    except Exception:
        app.logger.exception("Database insert failed")
        flash(
            "Could not save your message. Check the database connection.",
            "error"
        )

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

    return redirect(url_for("home") + "#contact")


if __name__ == "__main__":
    app.run(debug=True)