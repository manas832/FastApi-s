from sqlalchemy.orm import Session 
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI , Depends
from models import Products;
from sqlalchemy import create_engine
import database_models
from database import *
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)



#----------------Connecting with SSMS -------------------
# sql server name :- DESKTOP-F6N31KN\SQLEXPRESS
#authentication typye :- windows authentication
#DataBase Name :- FastAPI

# -----------Connection Done -------------------

database_models.base.metadata.create_all(bind = engine)

product_list = [
    Products(id=1, name="laptop", description="hp laptop", price=50000.0, quantity=10),
    Products(id=2, name="mobile", description="samsung mobile", price=20000.0, quantity=20),
    Products(id=3, name="tablet", description="lenovo tablet", price=15000.0, quantity=15),
    Products(id=4, name="headphones", description="sony headphones", price=5000.0, quantity=30),
    Products(id=5, name="keyboard", description="logitech keyboard", price=3000.0, quantity=25),
    Products(id=6, name="mouse", description="dell mouse", price=2000.0, quantity=40),
    Products(id=7, name="monitor", description="asus monitor", price=10000.0, quantity=12),   
    Products(id=8, name="printer", description="canon printer", price=8000.0, quantity=8),
    Products(id=9, name="router", description="tp-link router", price=4000.0, quantity=18),
    Products(id=10, name="external hard drive", description="seagate external hard drive", price=6000.0, quantity=22)
]



def get_db():
    db = session()
    try:        
        yield db 
    finally: 
        db.close()
#-----------------------------------------------------------------------------------
def init_db():
    db = session()
    
    count = db.query(database_models.Products).count();
    print("-------------------count is ----------------" , count)
    if count == 0 :

        for p in product_list:
            db.add(database_models.Products(**p.model_dump()))
        db.commit()

#---------------------------------------------------------------------------------------
@app.get("/")
def funct():
    
    return('greetings , welecome to python programming')

#-------------------------------------------------------------------------------

@app.get("/products/")
def get_all_product(db : Session = Depends(get_db)):
    db_products = db.query(database_models.Products).all()
    return db_products


#------------------------------------------------------------------------

@app.get('/products/{id}')
def get_by_id(id : int , db : Session = Depends(get_db)):
    
    prod = db.query(database_models.Products).filter(database_models.Products.id == id).first()
    if prod:
        return prod
    
    return "no matching product found";
    
    

#--------------------------------------------------------------------------------


@app.post('/products/')
def add_a_product(new_product: Products  , db : Session = Depends(get_db)):
    
    temp_id = new_product.id;
    
    lst = db.query(database_models.Products).all()

    for p in lst:
        if p.id == temp_id:
            return "product already exists"
    else:
        db.add(database_models.Products(**new_product.model_dump()))
        db.commit()
        print("new product added with id " , temp_id)
        
    

    return db.query(database_models.Products).all()


#-----------------------------------------------------------
@app.put('/products/{id}')
def update_product(id : int , new_product : Products , db : Session = Depends(get_db)):
    lst = db.query(database_models.Products).all()
    for p in lst:
        if p.id == (id) :
            p.id = new_product.id
            p.name = new_product.name
            p.description = new_product.description
            p.price = new_product.price
            p.quantity = new_product.quantity
            db.commit()
            return "product updated successfullly"

    return "no matching product found"
#----------------------------------------------------------------------------------


@app.delete('/products/{id}')
def delete_product(id : int , db : Session = Depends(get_db)):
    lst = db.query(database_models.Products).all()
    for p in lst:
        if p.id == (id) :
            db.delete(p)
            print('product deleted successfully')
            db.commit()
    

    
    return 'product not found.'
#---------------------------------------------------------------------------------------


