from flask import Flask, request, jsonify
from leave_routes import leave_routes

app = Flask(__name__)
app.register_blueprint(leave_routes)

if __name__ == '__main__':
    app.run(debug=True)