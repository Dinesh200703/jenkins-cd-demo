from flask import Flask

application = Flask(__name__)

@application.route("/")
def home():
    return """
    <h1>Jenkins CD Pipeline</h1>
    <h2>Application Successfully Deployed!</h2>
    <p>Continuous Deployment using Jenkins and Cloud</p>
    """

if __name__ == "__main__":
    application.run(host="0.0.0.0", port=5000)