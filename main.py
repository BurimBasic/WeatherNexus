from flask import Flask, render_template, send_from_directory, jsonify, request
import os

app = Flask(__name__, static_folder='.', template_folder='.')

# Store the current API key (in production, use proper storage)
current_api_key = os.environ.get('OPENWEATHER_API_KEY', 'your_openweathermap_api_key_here')

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/config', methods=['GET', 'POST'])
def handle_config():
    global current_api_key
    
    if request.method == 'POST':
        # Update API key
        data = request.get_json()
        if data and 'apiKey' in data:
            current_api_key = data['apiKey']
            return jsonify({'success': True, 'message': 'API key updated successfully'})
        else:
            return jsonify({'success': False, 'message': 'Invalid request'}), 400
    
    # GET request - return current API key
    return jsonify({
        'apiKey': current_api_key
    })

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)