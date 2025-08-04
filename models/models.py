from sqlalchemy import Column, Integer, String, Date, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True, autoincrement=True)
    contract_id = Column(String, index=True)
    endCustomer = Column(String)
    jenisItem = Column(String)
    status = Column(String)
    nomorKontrak = Column(String)
    marketer = Column(String)
    daysLeft = Column(Integer)
    notifType = Column(String)
    createdDate = Column(String)
    endDate = Column(String)
    source = Column(String)

engine = create_engine("sqlite:///data/notifications.db")
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)