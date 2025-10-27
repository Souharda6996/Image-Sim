from flask import Flask, request, jsonify
from PIL import Image
import io
import base64

app = Flask(__name__)

# Simple placeholder backend for image similarity
@app.route('/api/compare', methods=['POST'])
def compare():
    data = request.json
    # Expect base64 encoded images or simple file uploads
    return jsonify({'status':'success','message':'backend ready','data':data})

if __name__ == '__main__':
    app.run(debug=True)
