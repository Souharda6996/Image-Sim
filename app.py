from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import io

app = Flask(__name__)
CORS(app)

def compute_histogram_similarity(img1, img2):
    img1 = img1.resize((256, 256)).convert('RGB')
    img2 = img2.resize((256, 256)).convert('RGB')
    h1 = img1.histogram()
    h2 = img2.histogram()
    min_sum = sum(min(a, b) for a, b in zip(h1, h2))
    max_sum = sum(max(a, b) for a, b in zip(h1, h2))
    similarity = min_sum / max_sum if max_sum else 0.0
    return similarity

@app.route('/api/compare', methods=['POST', 'OPTIONS'])
def compare():
    if request.method == 'OPTIONS':
        return ('', 204)
    if 'imageA' not in request.files or 'imageB' not in request.files:
        return jsonify({'status': 'error', 'message': 'Both images are required.'}), 400
    fileA = request.files['imageA']
    fileB = request.files['imageB']
    try:
        img1 = Image.open(fileA.stream)
        img2 = Image.open(fileB.stream)
    except Exception as e:
        return jsonify({'status': 'error', 'message': f'Image processing error: {str(e)}'}), 400
    sim = compute_histogram_similarity(img1, img2)
    desc = 'Highly similar' if sim > 0.8 else ('Somewhat similar' if sim > 0.5 else 'Different')
    return jsonify({'status': 'success', 'similarity': round(sim, 3), 'description': desc})

if __name__ == '__main__':
    app.run(debug=True)
