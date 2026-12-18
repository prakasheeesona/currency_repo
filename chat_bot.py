from flask import Flask, request, jsonify,render_template,request 
from ollama import ChatCompletion,chat
app=Flask(__name__)

def ask_llm(question):
    response = chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content":"you are a helpful AI tutor"},
            {"role": "user", "content": question}
            ]
    )
    return response.message.content

@app.route("/", methods=["GET", "POST"])
def home():
    question=""
    answer=""
    if request.method == "POST":
        question = request.form.get("question")
        answer = ask_llm(question)
    return render_template("index.html", question=question, answer=answer)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

