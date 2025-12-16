from flask import jsonify

def success_response(data=None, message="Success"):
    resp = {"status": "success", "message": message}
    if data is not None:
        resp["data"] = data
    return jsonify(resp), 200

def error_response(message="Error", status_code=400):
    return jsonify({"status": "error", "message": message}), status_code