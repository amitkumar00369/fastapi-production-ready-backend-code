from sqlalchemy.orm import Session
from ..models.linearModel import LinearModel
from ..config.db import SessionLocal
from fastapi.encoders import jsonable_encoder

class MlService:

    @staticmethod
    def createMlModel(data: dict):
        print(data)
        db: Session = SessionLocal()
        try:
            new_record = LinearModel(**data)
            db.add(new_record)
            db.commit()
            db.refresh(new_record)
            return jsonable_encoder(new_record)
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()

    @staticmethod
    def getMlModel():
        db: Session = SessionLocal()
        try:
            results = db.query(LinearModel).order_by(LinearModel.id.asc()).all()
            return jsonable_encoder(results)
        finally:
            db.close()
