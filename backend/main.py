from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(# Enable CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this to your frontend's URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/hello")
async def get_hello():
    return {"message": "Hello World!" }
