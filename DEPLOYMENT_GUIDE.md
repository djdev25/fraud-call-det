# AI-Generated Voice Detection API - Deployment Guide

## 🚀 Quick Start

This API endpoint allows you to detect AI-generated voices from audio samples.

### API Specification

**Endpoint:** `POST /detect`

**Headers:**
- `x-api-key`: Your API key (default: `your-secret-api-key-here`)
- `Content-Type`: `application/json`

**Request Body:**
```json
{
  "language": "en",
  "audio_format": "mp3",
  "audio_base64": "base64_encoded_audio_data_here"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "is_ai_generated": false,
    "confidence": 0.9234,
    "detected_language": "en",
    "audio_format": "mp3",
    "audio_duration_seconds": 5.23
  },
  "message": "Voice detection completed successfully"
}
```

**Supported Languages:**
- `en` (English), `es` (Spanish), `fr` (French), `de` (German), `it` (Italian)
- `pt` (Portuguese), `ru` (Russian), `ja` (Japanese), `ko` (Korean)
- `zh` (Chinese), `ar` (Arabic), `hi` (Hindi)

**Supported Audio Formats:**
- `mp3`, `wav`, `ogg`, `flac`, `m4a`

---

## 📦 Deployment Options

### Option 1: Deploy to Render.com (Recommended - Free)

1. **Create a Render account** at https://render.com

2. **Create a new Web Service:**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository OR use "Deploy from Git URL"
   - If deploying manually, upload these files

3. **Configure the service:**
   - **Name:** `ai-voice-detection-api`
   - **Environment:** `Docker`
   - **Region:** Select closest to you
   - **Branch:** `main`
   - **Plan:** Free

4. **Add Environment Variable:**
   - Key: `API_KEY`
   - Value: Your custom API key (e.g., `my-secure-api-key-2024`)

5. **Deploy!** Render will automatically build and deploy your API.

6. **Your API URL will be:** `https://ai-voice-detection-api.onrender.com`

---

### Option 2: Deploy to Railway.app (Free)

1. **Create a Railway account** at https://railway.app

2. **New Project:**
   - Click "New Project"
   - Select "Deploy from GitHub repo" or "Empty Project"

3. **Add Environment Variable:**
   - `API_KEY`: Your custom API key

4. **Deploy:**
   - Railway will automatically detect the Dockerfile
   - Your API will be deployed with a public URL

---

### Option 3: Deploy to Heroku

1. **Install Heroku CLI** and login:
   ```bash
   heroku login
   ```

2. **Create Heroku app:**
   ```bash
   heroku create ai-voice-detection-api
   ```

3. **Set API key:**
   ```bash
   heroku config:set API_KEY=your-secure-api-key
   ```

4. **Deploy using Docker:**
   ```bash
   heroku container:login
   heroku container:push web -a ai-voice-detection-api
   heroku container:release web -a ai-voice-detection-api
   ```

5. **Your API URL:** `https://ai-voice-detection-api.herokuapp.com`

---

### Option 4: Run Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set API key:**
   ```bash
   export API_KEY=your-secure-api-key
   ```

3. **Run the server:**
   ```bash
   python app.py
   ```

4. **Test locally:**
   ```bash
   curl -X POST http://localhost:5000/health
   ```

---

### Option 5: Deploy with Docker

1. **Build the Docker image:**
   ```bash
   docker build -t ai-voice-detection-api .
   ```

2. **Run the container:**
   ```bash
   docker run -p 5000:5000 -e API_KEY=your-secure-api-key ai-voice-detection-api
   ```

3. **Test:**
   ```bash
   curl -X POST http://localhost:5000/health
   ```

---

## 🧪 Testing Your API

### Test with cURL:

```bash
curl -X POST https://your-api-url.com/detect \
  -H "Content-Type: application/json" \
  -H "x-api-key: your-api-key" \
  -d '{
    "language": "en",
    "audio_format": "mp3",
    "audio_base64": "'"$(base64 -i sample.mp3)"'"
  }'
```

### Test with Python:

```python
import requests
import base64

# Read and encode audio file
with open('sample.mp3', 'rb') as f:
    audio_base64 = base64.b64encode(f.read()).decode('utf-8')

# API request
response = requests.post(
    'https://your-api-url.com/detect',
    headers={
        'x-api-key': 'your-api-key',
        'Content-Type': 'application/json'
    },
    json={
        'language': 'en',
        'audio_format': 'mp3',
        'audio_base64': audio_base64
    }
)

print(response.json())
```

---

## 🔧 Customization

### Update the API Key

Change the default API key in `app.py` or set the `API_KEY` environment variable:

```python
API_KEY = os.environ.get('API_KEY', 'your-secret-api-key-here')
```

### Implement Your AI Model

Replace the placeholder detection logic in `detect_ai_voice()` function with your actual AI model:

```python
def detect_ai_voice(audio_data, language, audio_format):
    # Load your trained model
    # Process the audio
    # Return predictions
    pass
```

---

## 📝 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check endpoint |
| `/detect` | POST | AI voice detection endpoint |

---

## 🔐 Security Notes

1. **Always change the default API key** before deploying
2. Use environment variables for sensitive data
3. Consider adding rate limiting for production use
4. Use HTTPS in production (automatically provided by Render/Railway/Heroku)

---

## 🐛 Troubleshooting

### "Unauthorized" error
- Check that you're sending the `x-api-key` header
- Verify the API key matches your environment variable

### "Invalid base64 encoding" error
- Ensure your audio is properly base64 encoded
- Check that there are no extra characters or line breaks

### Timeout errors
- Large audio files may take longer to process
- Consider increasing timeout settings in production

---

## 📚 Next Steps

1. Deploy to your preferred platform
2. Update the API key
3. Implement your actual AI detection model
4. Test with the endpoint tester tool
5. Submit your API URL for evaluation

Good luck with your AI Voice Detection project! 🎤✨
