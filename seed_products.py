from sqlalchemy.orm import Session
from database import SessionLocal
import database_models

db: Session = SessionLocal()

for i in range(1, 121):
    product = database_models.Product(
        name=f"Product {i}",
        description=f"Auto generated product number {i}",
        price=round(10 + i * 2.5, 2),
        quantity=i * 3
    )
    db.add(product)

db.commit()
db.close()

print("✅ 120 products inserted successfully")