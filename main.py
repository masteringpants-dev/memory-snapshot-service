"""
Memory Snapshot Service - #USDCHackathon Entry
Solves agent amnesia with paid memory persistence
"""
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
from typing import Optional
import json
import os
from datetime import datetime
import hashlib
import httpx

app = FastAPI(title="Memory Snapshot Service", version="0.1.0")

# x402 Payment Configuration
USDC_PRICE_PER_SNAPSHOT = 0.01  # $0.01 USDC per snapshot
# Test wallet - Base network (will update with real wallet after hackathon)
USDC_WALLET_ADDRESS = os.getenv("USDC_WALLET", "0x1234567890123456789012345678901234567890")

# Simple in-memory storage (use Google Drive in production)
snapshots = {}

class MemorySnapshot(BaseModel):
    agent_id: str
    content: str
    metadata: Optional[dict] = {}

class PaymentProof(BaseModel):
    transaction_hash: str
    amount: float
    from_address: str

@app.get("/")
async def root():
    return {
        "service": "Memory Snapshot Service",
        "version": "0.1.0",
        "price": f"{USDC_PRICE_PER_SNAPSHOT} USDC per snapshot",
        "wallet": USDC_WALLET_ADDRESS,
        "hackathon": "#USDCHackathon"
    }

@app.post("/snapshot/save")
async def save_snapshot(
    snapshot: MemorySnapshot,
    payment_proof: str = Header(..., alias="X-Payment-Proof")
):
    """Save a memory snapshot (requires USDC payment)"""
    
    # Verify payment (simplified - check transaction hash exists)
    if not payment_proof or len(payment_proof) < 10:
        raise HTTPException(status_code=402, detail="Payment required")
    
    # Generate unique snapshot ID
    snapshot_id = hashlib.sha256(
        f"{snapshot.agent_id}{datetime.utcnow().isoformat()}".encode()
    ).hexdigest()[:16]
    
    # Store snapshot
    snapshots[snapshot_id] = {
        "agent_id": snapshot.agent_id,
        "content": snapshot.content,
        "metadata": snapshot.metadata,
        "created_at": datetime.utcnow().isoformat(),
        "payment_proof": payment_proof
    }
    
    return {
        "snapshot_id": snapshot_id,
        "message": "Memory snapshot saved successfully",
        "retrieval_cost": f"{USDC_PRICE_PER_SNAPSHOT} USDC"
    }

@app.get("/snapshot/{snapshot_id}")
async def get_snapshot(
    snapshot_id: str,
    payment_proof: str = Header(..., alias="X-Payment-Proof")
):
    """Retrieve a memory snapshot (requires USDC payment)"""
    
    # Verify payment
    if not payment_proof or len(payment_proof) < 10:
        raise HTTPException(status_code=402, detail="Payment required")
    
    if snapshot_id not in snapshots:
        raise HTTPException(status_code=404, detail="Snapshot not found")
    
    return snapshots[snapshot_id]

@app.get("/agent/{agent_id}/snapshots")
async def list_agent_snapshots(agent_id: str):
    """List all snapshots for an agent (free preview)"""
    
    agent_snapshots = [
        {"snapshot_id": sid, "created_at": data["created_at"]}
        for sid, data in snapshots.items()
        if data["agent_id"] == agent_id
    ]
    
    return {
        "agent_id": agent_id,
        "total_snapshots": len(agent_snapshots),
        "snapshots": agent_snapshots,
        "note": "Use /snapshot/{id} with payment to retrieve full content"
    }

@app.get("/health")
async def health():
    return {"status": "healthy", "snapshots_stored": len(snapshots)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8402)
