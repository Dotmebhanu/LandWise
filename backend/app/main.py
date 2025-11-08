from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import predict, compare, chatbot
import uvicorn

app = FastAPI(title="LandWise API")

# ✅ Allow frontend (React/Next.js) to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # You can later restrict this to your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Routers
app.include_router(predict.router, prefix="/predict", tags=["Prediction"])
app.include_router(compare.router, prefix="/compare", tags=["Comparison"])
app.include_router(chatbot.router, prefix="/chat", tags=["Chatbot"])

# ✅ Run directly (for local testing)
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

