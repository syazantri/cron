from models.models import Notification, SessionLocal, init_db
from datetime import datetime, timedelta
from services.gsheet_service import get_sheet_data

NOTIF_DAYS = [0, 1, 3, 7, 15, 30]
NOTIF_TYPES = {30: 'H-30', 15: 'H-15', 7: 'H-7', 3: 'H-3', 1: 'H-1', 0: 'H'}

def calculate_notifications():
    init_db()
    sheets = ["CONCO_DELCO", "KONTRAK_AM", "KONTRAK_DE"]
    today = datetime.today().date()
    db = SessionLocal()

    for sheet in sheets:
        data = get_sheet_data(sheet)
        for item in data:
            contract_id = f"{sheet.lower()}-{item.get('id')}"
            tanggal = item.get("tanggalBerakhir")
            if tanggal:
                try:
                    day, month, year = map(int, tanggal.split("/"))
                    end_date = datetime(year, month, day).date()
                    days_left = (end_date - today).days

                    milestone = None
                    for d in NOTIF_DAYS:
                        if days_left <= d:
                            milestone = d
                            break
                    if milestone is not None and 0 <= days_left <= 30:
                        notif_type = NOTIF_TYPES[milestone]
                        created_date = (end_date - timedelta(days=milestone)).strftime("%d-%m-%Y")
                        end_date_str = end_date.strftime("%d-%m-%Y")
                        db.query(Notification).filter_by(contract_id=contract_id).delete()

                        notif = Notification(
                            contract_id=contract_id,
                            endCustomer=item.get("endCustomer"),
                            jenisItem=item.get("jenisItem"),
                            status=item.get("status"),
                            nomorKontrak=item.get("nomorKontrak") or item.get("nomorCA"),
                            marketer=item.get("marketer"),
                            daysLeft=days_left,
                            notifType=notif_type,
                            createdDate=created_date,
                            endDate=end_date_str,
                            source=sheet 
                        )
                        db.add(notif)
                except Exception as e:
                    print("Error:", e)
    try:
        db.commit()
    except Exception as e:
        db.rollback()
        print("DB Error:", e)
    finally:
        db.close()

if __name__ == "__main__":
    calculate_notifications()
