from flask import Flask, request, jsonify
import base64
import io
import os
from functools import wraps

app = Flask(__name__)

# API Key for authentication (you should change this)
API_KEY = os.environ.get('API_KEY', 'your-secret-api-key-here')

def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('x-api-key')
        if not api_key or api_key != API_KEY:
            return jsonify({
                'error': 'Unauthorized',
                'message': 'Invalid or missing API key'
            }), 401
        return f(*args, **kwargs)
    return decorated_function

def validate_audio_format(audio_format):
    """Validate audio format"""
    valid_formats = ['mp3', 'wav', 'ogg', 'flac', 'm4a']
    return audio_format.lower() in valid_formats

def validate_language(language):
    """Validate language code"""
    valid_languages = ['en', 'es', 'fr', 'de', 'it', 'pt', 'ru', 'ja', 'ko', 'zh', 'ar', 'hi']
    return language.lower() in valid_languages

def detect_ai_voice(audio_data, language, audio_format):
    """
    AI Voice Detection Logic
    This is a placeholder - you should implement your actual detection model here
    
    Returns:
    - is_ai_generated: bool
    - confidence: float (0-1)
    - detected_language: str
    """
    
    # Placeholder logic - replace with your actual AI detection model
    # This is just for demonstration purposes
    
    # For demo purposes, we'll return a mock result
    # In production, you would:
    # 1. Decode the audio
    # 2. Extract features
    # 3. Run through your AI detection model
    # 4. Return the prediction
    
    import random
    
    # Mock detection result
    is_ai_generated = random.choice([True, False])
    confidence = round(random.uniform(0.75, 0.99), 4)
    
    return {
        'is_ai_generated': is_ai_generated,
        'confidence': confidence,
        'detected_language': language,
        'audio_format': audio_format,
        'audio_duration_seconds': round(random.uniform(1.0, 10.0), 2)
    }

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'AI Voice Detection API',
        'version': '1.0.0'
    }), 200

@app.route('/detect', methods=['POST'])
@require_api_key
def detect_voice():
    """
    Main endpoint for AI voice detection
    
    Expected JSON body:
    {
        "language": "en",
        "audio_format": "mp3",
        "audio_base64": "base64_encoded_audio_data"
    }
    """
    try:
        # Get JSON data
        data = request.get_json()
        
        if not data:
            return jsonify({
                'error': 'Bad Request',
                'message': 'Request body must be valid JSON'
            }), 400
        
        # Validate required fields
        required_fields = ['language', 'audio_format', 'audio_base64']
        missing_fields = [field for field in required_fields if field not in data]
        
        if missing_fields:
            return jsonify({
                'error': 'Bad Request',
                'message': f'Missing required fields: {", ".join(missing_fields)}'
            }), 400
        
        language = data.get('language')
        audio_format = data.get('audio_format')
        audio_base64 = data.get('audio_base64')
        
        # Validate language
        if not validate_language(language):
            return jsonify({
                'error': 'Bad Request',
                'message': f'Invalid language code: {language}'
            }), 400
        
        # Validate audio format
        if not validate_audio_format(audio_format):
            return jsonify({
                'error': 'Bad Request',
                'message': f'Invalid audio format: {audio_format}'
            }), 400
        
        # Validate base64 string
        if not audio_base64 or len(audio_base64) < 100:
            return jsonify({
                'error': 'Bad Request',
                'message': 'Invalid or empty audio_base64 data'
            }), 400
        
        # Decode base64 audio
        try:
            audio_data = base64.b64decode(audio_base64)
        except Exception as e:
            return jsonify({
                'error': 'Bad Request',
                'message': f'Invalid base64 encoding: {str(e)}'
            }), 400
        
        # Perform AI voice detection
        result = detect_ai_voice(audio_data, language, audio_format)
        
        # Return result
        return jsonify({
            'success': True,
            'data': result,
            'message': 'Voice detection completed successfully'
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': 'Internal Server Error',
            'message': str(e)
        }), 500

@app.errorhandler(404)
def not_found(e):
    return jsonify({
        'error': 'Not Found',
        'message': 'The requested endpoint does not exist'
    }), 404

@app.errorhandler(405)
def method_not_allowed(e):
    return jsonify({
        'error': 'Method Not Allowed',
        'message': 'The HTTP method is not allowed for this endpoint'
    }), 405

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
