from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from DatabaseConfig import engine, Base

from resource.ProductResource import router as product_router
from resource.CustomerResource import router as customer_router
from resource.PurchaseDetailsResource import router as purchase_details_router  

app = FastAPI(
    title="FastAPI + SQLAlchemy + MySQL Example",
    description="FastAPI + SQLAlchemy + MySQL Example",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# include routers
app.include_router(product_router)
app.include_router(customer_router)
app.include_router(purchase_details_router)

# create tables
Base.metadata.create_all(bind=engine)