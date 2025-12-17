# Shopify AI Analytics Service

A FastAPI-based AI analytics service that converts natural language business questions into ShopifyQL-style queries, executes them, and returns human-readable insights.

  🚀 Features

- Natural language question handling
- Intent classification
- ShopifyQL query generation
- Query validation & execution
- Human-readable explanations
- Modular, agent-based architecture
- Swagger UI for API testing

  🧠 Architecture Overview

 

api/
├── main.py                # FastAPI entry point
├── agent/                 # AI logic layer
│   ├── agent.py
│   ├── intent_classifier.py
│   ├── shopifyql_builder.py
│   ├── query_validator.py
│   └── response_explainer.py
├── schemas/               # Request/Response models
│   ├── request.py
│   └── response.py
├── services/              # External service layer
│   └── shopify_client.py

  🛠 Tech Stack

- Python 3.11
- FastAPI
- Uvicorn
- Pydantic


  ⚙️ Setup & Run Locally

  1️⃣ Create Virtual Environment
 bash
python -m venv venv311
venv311\Scripts\activate
 `

  2️⃣ Install Dependencies

 bash
pip install -r requirements.txt
 

  3️⃣ Run Server

 bash
python -m uvicorn api.main:app --reload --port 8000
 


  🧪 API Usage

  Health Check

 
GET /health
 

  Ask Question

 
POST /ask
 

 json
{
  "question": "How many orders were placed?"
}
 

 

  📖 Swagger Docs

 
http://127.0.0.1:8000/docs
 

 

  🔮 Future Improvements

* Replace mock Shopify client with real API
* Integrate LLM (OpenAI / Claude) for intent & query generation
* Add authentication & rate limiting
* Add unit tests

 
👤 Author

Raj Sharma