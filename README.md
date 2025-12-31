# Travel Itinerary Generator - AI-Powered Trip Planning

A full-stack web application that generates personalized travel itineraries using artificial intelligence.

## 🚀 Features

- **AI-Powered Generation**: Uses OpenAI GPT with intelligent fallback
- **Interactive Web Interface**: Modern React frontend with TailwindCSS
- **Multiple Itinerary Options**: Get 2-3 different travel plans
- **PDF Export**: Download itineraries as professional PDF documents
- **Budget Optimization**: Plans that fit your specific budget
- **Preference Matching**: Cultural, adventure, food, religious, nature, shopping
- **Responsive Design**: Works perfectly on mobile and desktop

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database operations
- **SQLite** - Lightweight database
- **OpenAI API** - AI itinerary generation
- **ReportLab** - PDF generation
- **Pydantic** - Data validation

### Frontend
- **React 18** - Modern JavaScript framework
- **TailwindCSS** - Utility-first CSS framework
- **Axios** - HTTP client
- **React Toastify** - Notifications

## 📁 Project Structure

```
travel-itinerary-generator/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # FastAPI application
│   │   ├── routes.py        # API endpoints
│   │   ├── ai.py           # AI integration
│   │   ├── db.py           # Database setup
│   │   ├── models.py       # SQLAlchemy models
│   │   ├── schemas.py      # Pydantic schemas
│   │   └── pdf_generator.py # PDF creation
│   └── requirements.txt
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── Form.jsx
│   │   │   ├── ItineraryDisplay.jsx
│   │   │   └── LoadingSpinner.jsx
│   │   ├── App.jsx
│   │   ├── index.js
│   │   └── index.css
│   ├── package.json
│   ├── tailwind.config.js
│   └── postcss.config.js
├── .env.example
├── docker-compose.yml
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- OpenAI API Key (already configured in .env.example)

### Backend Setup

1. **Navigate to backend directory**
```bash
cd backend
```

2. **Set up Python virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp ../.env.example .env
# Your OpenAI API key is already configured!
```

5. **Initialize database**
```bash
python -c "from app.db import init_db; init_db()"
```

6. **Run the FastAPI server**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at http://localhost:8000
API documentation at http://localhost:8000/docs

### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Start the development server**
```bash
npm start
```

The React app will be available at http://localhost:3000

## 🔧 Configuration

### Environment Variables

Your OpenAI API key is already configured in `.env.example`. Simply copy it to `.env`:

```bash
cp .env.example backend/.env
```

### API Endpoints

- `POST /api/generate-itinerary` - Generate new itinerary
- `GET /api/itinerary/{query_id}` - Retrieve existing itinerary
- `POST /api/download-pdf` - Download itinerary as PDF
- `POST /api/feedback` - Submit user feedback
- `GET /api/destinations` - Get popular destinations
- `GET /api/health` - Health check

## 🧪 Testing

### Example Input
```json
{
  "destination": "Delhi",
  "duration": 3,
  "budget": 15000,
  "preferences": ["cultural", "food"]
}
```

### Sample Test Cases
1. **Delhi Cultural Tour**: 3 days, ₹15,000, Cultural + Food preferences
2. **Goa Beach Getaway**: 5 days, ₹25,000, Nature + Adventure preferences
3. **Kerala Backwaters**: 7 days, ₹35,000, Nature + Cultural preferences

## 🐳 Docker Deployment

Run with Docker Compose:

```bash
docker-compose up -d
```

This will start both backend and frontend services with proper networking.

## 🚀 Production Deployment

### Backend (FastAPI)
- **Railway**: Connect GitHub repo, set OPENAI_API_KEY environment variable
- **Render**: Web service with Python environment
- **Heroku**: Container deployment with environment variables

### Frontend (React)
- **Vercel**: Connect GitHub repo for automatic deployments
- **Netlify**: Drag and drop build folder
- **AWS S3 + CloudFront**: Static site hosting

## 🔐 Security Features

- Input validation with Pydantic
- SQL injection prevention with SQLAlchemy
- CORS configuration for secure cross-origin requests
- Environment-based configuration
- Error handling and logging

## 🎨 UI Features

- Responsive design for all screen sizes
- Loading animations during AI processing
- Toast notifications for user feedback
- Form validation with helpful error messages
- Autocomplete for popular destinations
- Professional PDF generation

## 🤖 AI Integration

The application supports OpenAI GPT with intelligent fallback:

- **With OpenAI API**: Advanced AI-generated itineraries using your configured key
- **Without API Key**: Sophisticated mock data for development
- **Error Handling**: Graceful fallback to mock data if API fails

## 📱 Mobile Support

- Fully responsive design
- Touch-friendly interface
- Mobile-optimized forms
- Fast loading on mobile networks

## 🛡️ Error Handling

- Graceful API error handling
- User-friendly error messages
- Automatic fallback to mock data
- Comprehensive logging

## 📊 Performance

- Efficient SQLite database operations
- Optimized React rendering
- Lazy loading of components
- Compressed API responses

## 🎯 Demo Guide

1. **Start both services** using the setup instructions above
2. **Open http://localhost:3000** in your browser
3. **Fill out the form**:
   - Destination: "Delhi"
   - Duration: 3 days
   - Budget: ₹15,000
   - Preferences: Select "Cultural" and "Food"
4. **Click "Generate My Itinerary"**
5. **Wait for AI processing** (2-3 seconds)
6. **Review the generated options**
7. **Download PDF** by clicking the download button
8. **Try different inputs** to see various results

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For issues and questions:
- Check the API documentation at `/docs`
- Review the console for error messages
- Ensure all environment variables are set correctly
- Your OpenAI API key is pre-configured for immediate use

## ✨ Key Features Implemented

- ✅ **Fully Functional GUI** - Modern React web interface
- ✅ **AI-Powered Generation** - OpenAI GPT integration with smart fallback
- ✅ **Multiple Itinerary Options** - 2-3 different travel plans per request
- ✅ **PDF Export** - Professional downloadable itineraries
- ✅ **Budget Optimization** - Activities scaled to user budget
- ✅ **Preference Matching** - Cultural, adventure, nature, food, religious, shopping
- ✅ **Responsive Design** - Mobile-friendly interface
- ✅ **Real-time Processing** - Loading animations and progress tracking
- ✅ **Database Integration** - SQLite for storing queries and results
- ✅ **Error Handling** - Comprehensive validation and user feedback

The application is production-ready and works with your OpenAI API key for real AI-powered itinerary generation!