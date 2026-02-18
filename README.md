# 🎯 Opportunity Awareness API

An AI-powered backend service that helps users discover hobby-related
opportunities such as workshops, competitions, events, meetups, and
bootcamps based on their interests and location.

This API uses search aggregation and Large Language Models to extract
and return structured opportunity data.

------------------------------------------------------------------------

## 🚀 Features

-   🔍 Search opportunities based on hobbies
-   🧠 AI-powered event extraction and structuring
-   📍 Location-based filtering
-   ⭐ Relevance scoring for events
-   🧹 Automatic duplicate removal
-   📦 Clean JSON responses
-   📑 Auto-generated API documentation

------------------------------------------------------------------------

## 🏗️ Architecture

    Client / Frontend
            ↓
    FastAPI Backend
            ↓
    Opportunity Service Layer
            ↓
    Search API + LLM Processing

------------------------------------------------------------------------

## 🛠️ Tech Stack

-   FastAPI
-   Python
-   Pydantic
-   Tavily Search API
-   Google Generative AI (Gemini)
-   Uvicorn
-   Ngrok (for public exposure during development)

------------------------------------------------------------------------

## 📦 Installation

### 1️⃣ Clone Repository

``` bash
git clone https://github.com/your-username/opportunity-awareness-api.git
cd opportunity-awareness-api
```

------------------------------------------------------------------------

### 2️⃣ Create Virtual Environment

``` bash
python -m venv venv
```

Activate environment:

#### Windows

    venv\Scripts\activate

#### Mac/Linux

    source venv/bin/activate

------------------------------------------------------------------------

### 3️⃣ Install Dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

### 4️⃣ Configure Environment Variables

Create `.env` file:

    TAVILY_API_KEY=your_tavily_key
    GOOGLE_API_KEY=your_google_key

------------------------------------------------------------------------

## ▶️ Running The API

Start FastAPI server:

``` bash
uvicorn main:app --reload
```

Server will run at:

    http://127.0.0.1:8000

------------------------------------------------------------------------

## 🌐 Public API Exposure (Optional)

You can expose the API publicly using ngrok:

``` bash
ngrok http 8000
```

Ngrok will generate a public URL.

------------------------------------------------------------------------

## 📑 API Documentation

Once server is running:

    http://127.0.0.1:8000/docs

------------------------------------------------------------------------

## 📌 API Endpoints

------------------------------------------------------------------------

### 🟢 Health Check

#### GET /

Returns server status.

##### Response

``` json
{
  "message": "Opportunity API is running"
}
```

------------------------------------------------------------------------

### 🎯 Find Opportunities

#### POST /find-opportunities

Returns structured opportunity data based on user preferences.

------------------------------------------------------------------------

## 📥 Request Body

``` json
{
  "hobbies": ["Music"],
  "opportunity_types": ["Events", "Workshops"],
  "location": "Delhi NCR",
  "max_results": 3
}
```

------------------------------------------------------------------------

### Parameters

  Field               Type             Required   Description
  ------------------- ---------------- ---------- ------------------------
  hobbies             List\[string\]   ✅         User hobbies
  opportunity_types   List\[string\]   ✅         Types of opportunities
  location            String           ❌         Search location
  max_results         Integer          ❌         Results per hobby

------------------------------------------------------------------------

## 📤 Response Format

``` json
{
  "total_events": 3,
  "events": [
    {
      "Title": "Music Workshop",
      "Short Description": "Hands-on music production workshop.",
      "Location": "Delhi",
      "Date": "2026-05-20",
      "URL": "https://example.com",
      "Relevance Score": 9,
      "Hobby": "Music",
      "Opportunity Type": "Events, Workshops"
    }
  ]
}
```

------------------------------------------------------------------------

## ⚠️ Error Handling

The API may return:

-   Invalid request format
-   Missing required fields
-   External API failures

------------------------------------------------------------------------

## 📂 Project Structure

    project/
    │
    ├── main.py
    ├── opportunity_service.py
    ├── requirements.txt
    ├── .env
    └── README.md

------------------------------------------------------------------------

## 🔒 Security Notes

-   API keys must be stored in `.env`
-   Never commit `.env` to GitHub
-   Add `.env` to `.gitignore`

------------------------------------------------------------------------

## 📈 Future Improvements

-   Authentication support
-   Caching for performance
-   Database integration
-   Async processing
-   Production deployment
-   Frontend dashboard

------------------------------------------------------------------------

## 👤 Author

Your Name\
GitHub: https://github.com/your-username
