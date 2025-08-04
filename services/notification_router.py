from fastapi import APIRouter
from models.models import SessionLocal, Notification

router = APIRouter(prefix="/api")

@router.get("/notifications")
def get_notifications():
    db = SessionLocal()
    notifs = db.query(Notification).all()
    result = [
        {
            "id": n.contract_id,
            "endCustomer": n.endCustomer,
            "jenisItem": n.jenisItem,
            "status": n.status,
            "nomorKontrak": n.nomorKontrak,
            "marketer": n.marketer,
            "daysLeft": n.daysLeft,
            "type": n.notifType,
            "createdDate": n.createdDate,
            "endDate": n.endDate,
            "source": n.source,
        }
        for n in notifs
    ]
    db.close()
    return result
