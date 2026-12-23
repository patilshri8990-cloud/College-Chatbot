
from flask import Flask, render_template, request, session, redirect, url_for
import json
import ollama

app = Flask(__name__)

# Secret key for session management
app.secret_key = "college-chatbot-demo-secret"


# Load college information from JSON file
def load_college_data():
    with open("college_data.json", "r", encoding="utf-8") as file:
        return json.load(file)


# Generate AI chatbot answer using Ollama

def get_answer(question):
    college_data = load_college_data()

    # Get previous conversation
    history = session.get("history", [])

    # Prepare conversation messages
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful College Assistant. "
                "Answer using only the college information below. "
                "If information is unavailable, tell the user to "
                "contact the college office. Do not invent details.\n\n"
                "College Information:\n"
                + json.dumps(college_data, indent=2)
            )
        }
    ]

    # Add previous conversation to memory
    for chat in history[-10:]:
        messages.append({
            "role": "user",
            "content": chat["question"]
        })
        messages.append({
            "role": "assistant",
            "content": chat["answer"]
        })

    # Add current question
    messages.append({
        "role": "user",
        "content": question
    })

    try:
        response = ollama.chat(
            model="llama3.2:3b",
            messages=messages
        )

        return response["message"]["content"]

    except Exception as e:
        print("Ollama Error:", e)
        return "Sorry, I cannot connect to the AI right now."


        return response["message"]["content"]

    except Exception as e:
        print("Ollama Error:", e)
        return "Sorry, I cannot connect to the AI right now. Please try again."


# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    if "history" not in session:
        session["history"] = []

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        if question:
            answer = get_answer(question)

            history = session["history"]

            history.append({
                "question": question,
                "answer": answer
            })

            session["history"] = history

    return render_template(
        "index.html",
        history=session["history"]
    )


# Clear chat history
@app.route("/clear")
def clear_history():
    session.pop("history", None)
    return redirect(url_for("home"))


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)
