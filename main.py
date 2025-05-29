from flask import Flask, render_template, send_from_directory, jsonify
import os

app = Flask(__name__, static_folder='.', template_folder='.')

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/config')
def get_config():
    return jsonify({
        'apiKey': os.environ.get('OPENWEATHER_API_KEY', 'your_openweathermap_api_key_here')
    })

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)