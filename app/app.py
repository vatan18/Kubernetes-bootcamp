"""Vatan Daily Tracker — Kubernetes Bootcamp demo application.

Modified and maintained by Vatan Vikas Singh.
See THIRD_PARTY_NOTICES.md for upstream attribution and licensing notes.
"""
from datetime import date, time
import os

import psycopg2
from psycopg2 import Error
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-in-production")


def create_connection():
    try:
        connection = psycopg2.connect(
            user=os.getenv("DB_USERNAME"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT", "5432"),
            database=os.getenv("DB_NAME"),
            connect_timeout=5,
        )
        return connection
    except Error as exc:
        app.logger.exception("Unable to connect to PostgreSQL: %s", exc)
        return None


def ensure_schema(connection):
    """Create the original goals table and add tracker fields safely."""
    with connection.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS goals (
                id SERIAL PRIMARY KEY,
                goal_name VARCHAR(255) NOT NULL
            )
        """)
        cursor.execute("ALTER TABLE goals ADD COLUMN IF NOT EXISTS completed BOOLEAN NOT NULL DEFAULT FALSE")
        cursor.execute("ALTER TABLE goals ADD COLUMN IF NOT EXISTS due_date DATE")
        cursor.execute("ALTER TABLE goals ADD COLUMN IF NOT EXISTS reminder_time TIME")
        cursor.execute("ALTER TABLE goals ADD COLUMN IF NOT EXISTS created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()")
    connection.commit()


@app.route("/", methods=["GET"])
def index():
    connection = create_connection()
    if not connection:
        return render_template("index.html", goals=[], completed_count=0, db_error=True, today=date.today()), 503
    try:
        ensure_schema(connection)
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, goal_name, completed, due_date, reminder_time, created_at
                FROM goals
                ORDER BY completed ASC, due_date ASC NULLS LAST, created_at DESC
            """)
            goals = cursor.fetchall()
        completed_count = sum(1 for goal in goals if goal[2])
        return render_template("index.html", goals=goals, completed_count=completed_count, db_error=False, today=date.today())
    except Error:
        app.logger.exception("Unable to load goals")
        return render_template("index.html", goals=[], completed_count=0, db_error=True, today=date.today()), 500
    finally:
        connection.close()


@app.route("/add_goal", methods=["POST"])
def add_goal():
    goal_name = (request.form.get("goal_name") or "").strip()
    due_date = request.form.get("due_date") or None
    reminder_time = request.form.get("reminder_time") or None
    if not goal_name:
        flash("Add a title before saving your goal.", "error")
        return redirect(url_for("index"))
    if len(goal_name) > 255:
        flash("Goal titles must be 255 characters or fewer.", "error")
        return redirect(url_for("index"))

    connection = create_connection()
    if not connection:
        flash("Database is unavailable. Please try again.", "error")
        return redirect(url_for("index"))
    try:
        ensure_schema(connection)
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO goals (goal_name, due_date, reminder_time) VALUES (%s, %s, %s)",
                (goal_name, due_date, reminder_time),
            )
        connection.commit()
        flash("Goal added to your day.", "success")
    except (Error, ValueError):
        connection.rollback()
        app.logger.exception("Unable to add goal")
        flash("Could not save this goal. Check the date and time and try again.", "error")
    finally:
        connection.close()
    return redirect(url_for("index"))


@app.route("/toggle_goal", methods=["POST"])
def toggle_goal():
    goal_id = request.form.get("goal_id", type=int)
    if goal_id is None:
        return redirect(url_for("index"))
    connection = create_connection()
    if connection:
        try:
            with connection.cursor() as cursor:
                cursor.execute("UPDATE goals SET completed = NOT completed WHERE id = %s", (goal_id,))
            connection.commit()
        except Error:
            connection.rollback()
            app.logger.exception("Unable to update goal")
            flash("Could not update that goal.", "error")
        finally:
            connection.close()
    return redirect(url_for("index"))


@app.route("/remove_goal", methods=["POST"])
def remove_goal():
    goal_id = request.form.get("goal_id", type=int)
    if goal_id is not None:
        connection = create_connection()
        if connection:
            try:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM goals WHERE id = %s", (goal_id,))
                connection.commit()
                flash("Goal removed.", "success")
            except Error:
                connection.rollback()
                app.logger.exception("Unable to remove goal")
                flash("Could not remove that goal.", "error")
            finally:
                connection.close()
    return redirect(url_for("index"))


@app.route("/health", methods=["GET"])
def health_check():
    connection = create_connection()
    if not connection:
        return "Database unavailable", 503
    connection.close()
    return "OK", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
