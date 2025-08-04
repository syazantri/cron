from fastapi import FastAPI
from services.notification_router import router as notif_router
from services.scheduler import init_db, calculate_notifications
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

init_db()
calculate_notifications()

app.include_router(notif_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
