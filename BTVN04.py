from sqlalchemy import Column, Integer, String
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import Session, declarative_base, sessionmaker

DATABASE_URL = "mysql+pymysql://root:Toanidol*123@localhost:3306/ecommerce_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autoflush = False, autocommit = False, bind = engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI()

class StudentModel(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key = True, index = True)
    full_name = Column(String(100))
    email = Column(String(100), unique = True)

Base.metadata.create_all(bind = engine)

def delete_student(db: Session, student_id: int):
    student = db.query(StudentModel).filter(StudentModel.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Học viên không tồn tại trong hệ thống"
        )
    data = {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email
    }
    db.delete(student)
    db.commit()
    return data

@app.delete("/students/{student_id}")
def remove_student(student_id: int, db: Session = Depends(get_db)):
    student = delete_student(db, student_id)
    return {
        "message": "Xóa học viên thành công",
        "data": student
    }