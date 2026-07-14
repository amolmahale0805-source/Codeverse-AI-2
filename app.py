from flask import Flask , render_template , request

from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/submit",methods=["POST"])
def submit():
    question = request.form["searched"]
    
    response = client.chat.completions.create(model="llama-3.3-70b-versatile",messages=[{"role": "user","content": question}])

    answer = response.choices[0].message.content

    return f"""
    <h2>Your Question</h2>
    <p>{question}</p>

    <h2>AI Response</h2>
    <pre>{answer}</pre>
    """

if __name__=="__main__":
    app.run(debug=True, port=8000)