from uuid import uuid4
from flask import Flask, request, jsonify
from blockchain import Blockchain


app = Flask(__name__)
node_id = str(uuid4()).replace("-", "")[:12]
blockchain = Blockchain(difficulty=3)


@app.route("/", methods=["GET"])
def say_hi():
    return jsonify({"message": "Initalized the project with flask"})


app.run(host="0.0.0.0", port=5000)
