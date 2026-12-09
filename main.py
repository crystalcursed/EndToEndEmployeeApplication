from fastapi import FastAPI
from sqlalchemy import text
from database import engine

app = FastAPI()

@app.get("/")
def home():

    return {
        "message": "Connected to TiDB"
    }

@app.get("/employees")
def get_employees():

    with engine.connect() as conn:

        result = conn.execute(
            text("SELECT * FROM EMPLOYEE")
        )

        employees = []

        for row in result:

            employees.append({
                "eid": row.EID,
                "name": row.EMPLOYEE_NAME,
                "age": row.EMPLOYEE_AGE,
                "designation": row.DESIGNATION
            })

        return employees