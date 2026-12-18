from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

app = FastAPI(title="FinPay Secure API", version="1.0.0")

# In-memory mock ledger
ACCOUNTS = {
    "acc_101": {"owner": "surya", "balance": 50000.0},
    "acc_102": {"owner": "demo", "balance": 12000.0},
}

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Content-Security-Policy"] = "default-src 'none'"
    response.headers["Cache-Control"] = "no-store"
    return response

class TransferRequest(BaseModel):
    from_account: str
    to_account: str
    amount: float = Field(..., gt=0, le=100000)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/transfer")
def transfer_funds(req: TransferRequest):
    if req.from_account not in ACCOUNTS or req.to_account not in ACCOUNTS:
        raise HTTPException(status_code=404, detail="Account not found")
    if ACCOUNTS[req.from_account]["balance"] < req.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    ACCOUNTS[req.from_account]["balance"] -= req.amount
    ACCOUNTS[req.to_account]["balance"] += req.amount
    return {"status": "success", "new_balance": ACCOUNTS[req.from_account]["balance"]}
