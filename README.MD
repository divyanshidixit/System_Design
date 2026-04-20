url-shortener/
├── app/
│   ├── __init__.py
│   ├── main.py          ← FastAPI app + routes
│   ├── database.py      ← PostgreSQL connection
│   ├── models.py        ← DB table definitions
│   ├── schemas.py       ← Request/Response shapes
│   ├── encoder.py       ← Base62 logic (the heart!)
│   └── crud.py          ← DB operations
├── docker-compose.yml   ← FastAPI + PostgreSQL together
├── Dockerfile           ← Container for our app
├── requirements.txt
└── .env                 ← DB credentials