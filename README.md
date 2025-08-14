# Cinevo - AI Automotive Video Platform

Professional Australian automotive commercials in under 5 minutes.

## 🚀 Quick Start

### 1. Environment Setup

\`\`\`bash
# Clone and setup
git clone <your-repo>
cd cinevo-production

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
\`\`\`

### 2. Configuration

\`\`\`bash
# Copy environment template
cp .env.example .env

# Edit .env with your API keys
OPENAI_API_KEY=your_openai_api_key_here
SHOTSTACK_API_KEY=your_shotstack_api_key_here
\`\`\`

### 3. Run the System

\`\`\`bash
# Development server
python main.py

# Or with uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
\`\`\`

### 4. Test the API

\`\`\`bash
# Health check
curl http://localhost:8000/health

# Create video
curl -X POST "http://localhost:8000/api/v1/create-video" \
  -H "Content-Type: application/json" \
  -d '{
    "listing_url": "https://example.com/car-listing",
    "manual_data": {
      "year": "2017",
      "make": "Toyota",
      "model": "Corolla",
      "price": "$26,990"
    }
  }'
\`\`\`

## 🐳 Docker Deployment

\`\`\`bash
# Build and run
docker-compose up --build

# Production deployment
docker-compose -f docker-compose.prod.yml up -d
\`\`\`

## 🧪 Testing

\`\`\`bash
# Run test script
python scripts/test_system.py

# Run unit tests (when implemented)
pytest tests/
\`\`\`

## 📊 API Endpoints

- `GET /` - Service info
- `GET /health` - Health check
- `POST /api/v1/create-video` - Create commercial
- `GET /api/v1/video/{video_id}` - Get video status

## 🏗️ Architecture

\`\`\`
src/
├── core/           # Configuration, logging, exceptions
├── models/         # Data models
├── services/       # Business logic
│   ├── cinevo_service.py      # Main orchestrator
│   ├── content_analyzer.py    # Web scraping & analysis
│   ├── script_generator.py    # AI script generation
│   ├── voiceover_engine.py    # AI voiceover
│   └── video_producer.py      # Video production
└── main.py         # FastAPI application
\`\`\`

## 🔧 Production Features

- ✅ **Modular Architecture** - Clean separation of concerns
- ✅ **Environment Configuration** - No hardcoded secrets
- ✅ **Professional Logging** - Structured logging with colors
- ✅ **Error Handling** - Comprehensive exception handling
- ✅ **Health Checks** - Service monitoring endpoints
- ✅ **Docker Support** - Container deployment ready
- ✅ **API Documentation** - Auto-generated OpenAPI docs
- ✅ **Type Safety** - Full Pydantic models
- ✅ **Async/Await** - High-performance async operations

## 🎯 Key Improvements

1. **Production Architecture** - Modular, scalable design
2. **Security** - Environment variables, no hardcoded keys
3. **Monitoring** - Health checks, structured logging
4. **Error Handling** - Graceful failure handling
5. **Documentation** - Comprehensive API docs
6. **Testing** - Test framework and scripts
7. **Deployment** - Docker and docker-compose ready

## 🎯 Simple Copy-Paste Version

For users with no coding experience, use the simple single-file version:

### Quick Start (No Experience Required)

1. **Copy the code** from `cinevo_simple.py`
2. **Add your API keys** at the top of the file:
   \`\`\`python
   OPENAI_API_KEY = "your-actual-openai-key"
   SHOTSTACK_API_KEY = "your-actual-shotstack-key"
   \`\`\`
3. **Run in terminal:**
   \`\`\`bash
   pip install requests
   python cinevo_simple.py
   \`\`\`

That's it! The system will create a professional car commercial script and voiceover automatically.

### What You'll Get:
- ✅ Professional Australian commercial script
- ✅ High-quality AI voiceover (saved as MP3)
- ✅ Clear progress messages
- ✅ Error handling with helpful messages

### API Keys Needed:
- **OpenAI API Key**: Get from https://platform.openai.com/api-keys
- **Shotstack API Key**: Get from https://shotstack.io (optional for testing)

## 📈 Next Steps

- [ ] Add Redis for job storage
- [ ] Implement webhook notifications
- [ ] Add authentication/authorization
- [ ] Create admin dashboard
- [ ] Add metrics and monitoring
- [ ] Implement rate limiting
- [ ] Add video thumbnail generation
- [ ] Create batch processing
\`\`\`

\`\`\`python file="scripts/run_production.py"
#!/usr/bin/env python3
"""
Production runner script
"""

import os
import sys
import subprocess

def main():
    """Run production server"""
    print("🚀 Starting Cinevo Production Server")
    
    # Check environment
    required_vars = ['OPENAI_API_KEY', 'SHOTSTACK_API_KEY']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print(f"❌ Missing environment variables: {', '.join(missing_vars)}")
        print("Please set them in .env file or environment")
        sys.exit(1)
    
    # Create logs directory
    os.makedirs('logs', exist_ok=True)
    
    # Run server
    cmd = [
        'uvicorn', 'main:app',
        '--host', '0.0.0.0',
        '--port', '8000',
        '--workers', '1',
        '--log-level', 'info'
    ]
    
    try:
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\n🛑 Server stopped")
    except subprocess.CalledProcessError as e:
        print(f"❌ Server failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
