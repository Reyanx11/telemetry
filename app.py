# from fastapi import FastAPI
# from pydantic import BaseModel
# from uuid import uuid4
# import time
# import random

# from opentelemetry import trace
# from telemetry import setup_telemetry
# from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

# setup_telemetry()
# app = FastAPI()
# FastAPIInstrumentor.instrument_app(app)

# tracer = trace.get_tracer(__name__)

# orders = {}

# class OrderRequest(BaseModel):
#     amount : float

# class OrderResponse(BaseModel):
#     status:str
#     order_id:str


# @app.get("/")
# def root():
#     return {"status":"running"}

# @app.post("/create-order",response_model= OrderResponse)
# def create_order(order : OrderRequest):
#     order_id = str(uuid4())
#     orders[order_id] = {
#         "amount": order.amount,
#         "status" : "created",
#     }
#     return {"order_id":order_id,"status":"created"}

# @app.post("/pay/{order_id}", response_model=OrderResponse)
# def payment(order_id: str):
#     if order_id not in orders:
#         return {"error":"order not found"}

#     with tracer.start_as_current_span("process-payment") as span:
#         span.set_attribute("order_id", order_id)
#         span.set_attribute("amount", orders[order_id]["amount"])

#         time.sleep(2)
#         success = random.choice([True, False])
#         status = "paid" if success else "failed"
#         orders[order_id]["status"] = status

#         span.set_attribute("payment.status", status)

#     return {"order_id": order_id, "status": status}


# @app.get("/status/{order_id}",response_model=OrderResponse)
# def status(order_id:str):
#     return orders.get(order_id,{"error":"Not found"})

