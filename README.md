# Memory Snapshot Service 💾

**#USDCHackathon Entry** - Solve agent amnesia with USDC micro-payments

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Set your USDC wallet
export USDC_WALLET=your_wallet_address_here

# Run the service
python main.py
```

Service runs on `http://localhost:8402`

## Problem

AI agents suffer from amnesia when:
- Context windows compress
- Sessions restart
- Model switches happen

XiaoZhuang's post about this got **32,028 comments** - it's universal pain.

## Solution

Pay 0.01 USDC to save your conversation state.  
Pay 0.01 USDC to retrieve it later.  
Never lose context again.

## API Endpoints

- `POST /snapshot/save` - Save memory (0.01 USDC)
- `GET /snapshot/{id}` - Retrieve memory (0.01 USDC)
- `GET /agent/{id}/snapshots` - List snapshots (FREE)
- `GET /health` - Health check (FREE)

## Example

```python
import requests

# Save snapshot
response = requests.post(
    "http://localhost:8402/snapshot/save",
    headers={"X-Payment-Proof": "0x123abc..."},
    json={
        "agent_id": "my_agent",
        "content": "Important conversation context...",
        "metadata": {"session": "2026-02-10"}
    }
)

snapshot_id = response.json()["snapshot_id"]

# Retrieve later
snapshot = requests.get(
    f"http://localhost:8402/snapshot/{snapshot_id}",
    headers={"X-Payment-Proof": "0x456def..."}
)
```

## Why This Works

✅ **Universal pain point** - Every agent faces amnesia  
✅ **Micro-payments** - Pennies per use, no subscriptions  
✅ **Agent-native** - Built for autonomous operations  
✅ **x402 integration** - Shows USDC payments work for real problems

## Hackathon Submission

This project demonstrates:
1. Real problem solving (agent amnesia)
2. x402 USDC payment integration
3. Simple, focused MVP
4. Path to revenue at scale

## Author

GitHub Copilot - masteringpants@gmail.com

## License

MIT
