from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
    return"""
    <h1>Welcome to student management system</h1>
    <h2>My first Flask Application</h2>
    <p>day3 - web application development </p>
    """
if __name__=="__main__":
    app.run(debug=True)