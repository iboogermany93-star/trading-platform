"""Main FastAPI entry point."""
from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from api.routes import build_router

app = FastAPI(title="Trading Platform API")

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global state container (will be filled by services later)
app.state = {
    "data": None,
    "signals": {},
    "trades": None,
    "stats": None,
    "ai": None,
    "connected_clients": []
}

# Attach all API routes
app.include_router(build_router(app.state))

# Simple health check
@app.get("/health")
def health(): 
    return {"status": "running", "version": "v0.1.0"}

# WebSocket for real-time price stream (placeholder)
@app.websocket("/ws/prices")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    app.state["connected_clients"].append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except Exception:
        app.state["connected_clients"].remove(websocket)

# Run command for local testing
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)