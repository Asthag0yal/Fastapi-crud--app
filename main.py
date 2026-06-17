import models, schemas, crud
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import session
from database import engine, Sessionlocal, Base
from typing import List

Base.metadata.create_all(bind=engine)

app = FastAPI()

#dependency with the DB
def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()    



#endpoints
@app.post('/employees', response_model= schemas.EmployeeOut)
def create_employee(employee: schemas.EmployeeCreate, db: session = Depends(get_db)):
    return crud.create_employee(db, employee)


# 2. get all employees
@app.get('/employees', response_model=List[schemas.EmployeeOut])
def get_employee(db: session = Depends(get_db)):
    return crud.get_employees(db)



# 3.get a specific employee
@app.get('/employees/{emp_id}', response_model= schemas.EmployeeOut)
def get_employee(emp_id: int, db: session = Depends(get_db)):
    employee = crud.get_employee(db, emp_id)
    if employee is None:
        raise HTTPException(status_code=404, detil='Employee Not found')
    return employee



# 4. update an employee
@app.put('/employees/{emp_id}', response_model = schemas.EmployeeOut)
def update_employee(emp_id:int, employee: schemas.EmployeeUpdate, db:session=Depends(get_db)):
    db_employee = crud.update_employee(db, emp_id, employee)
    if db_employee is None:
        raise HTTPException(status_code=404, detail='Employee Not found')
    return db_employee


# 5. delete an employee
@app.delete('/employee/{emp_id}', response_model=dict)
def delete_employee(emp_id: int, db:session = Depends(get_db)):
    employee = crud.delete_employee(db, emp_id)
    if employee is None:
        raise HTTPException(status_code=404, detail='Employee Not found')
    return {'detail': 'Employee deleted'}
    


    





