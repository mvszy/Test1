from flask import Flask, request, jsonify
from flask_cors import CORS
import seedream
import nanobanana
import vo3

app = Flask(__name__)
CORS(app)

@app.route('/generate_ugc', methods=['POST'])
def generate_ugc_endpoint():
    prompt = request.form.get('prompt')
    photo = request.files.get('photo')
    result = seedream.generate_ugc(prompt=prompt, photo=photo)
    return jsonify({'result': result})

@app.route('/generate_ad', methods=['POST'])
def generate_ad_endpoint():
    prompt = request.form.get('prompt')
    photo = request.files.get('photo')
    result = nanobanana.generate_ad_video(prompt=prompt, photo=photo)
    return jsonify({'result': result})

@app.route('/convert_ad_copy', methods=['POST'])
def convert_ad_copy_endpoint():
    ad_copy = request.form.get('ad_copy')
    photo = request.files.get('photo')
    result = vo3.convert_ad_copy_to_photo(ad_copy=ad_copy, photo=photo)
    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(debug=True, port=5000)