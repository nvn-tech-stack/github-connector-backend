from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.routes.index import router as index_router 

app=FastAPI()
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"   
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        
    allow_credentials=True,
    allow_methods=["*"],        
    allow_headers=["*"],          
)

# handle the http exceptions
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status_code": exc.status_code,
            "success": False,
            "message": exc.detail
        }
    )

app.include_router(index_router,prefix="/v1")

@app.get("/")
def home():
    return {
        "message":"server is a running"
    }