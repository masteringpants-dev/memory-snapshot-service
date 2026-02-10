"""
Test client for Memory Snapshot Service
Demonstrates how agents use the service
"""
import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8402"

def test_service():
    print("🧪 Testing Memory Snapshot Service\n")
    
    # 1. Check service health
    print("1️⃣ Checking service health...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"   Status: {response.json()}\n")
    
    # 2. Get service info
    print("2️⃣ Getting service info...")
    response = requests.get(f"{BASE_URL}/")
    print(f"   {json.dumps(response.json(), indent=2)}\n")
    
    # 3. Save a snapshot (with mock payment)
    print("3️⃣ Saving memory snapshot...")
    snapshot_data = {
        "agent_id": "test_agent_001",
        "content": "Important conversation: User asked about arc flash calculations. I explained NFPA 70E requirements.",
        "metadata": {
            "session": datetime.utcnow().isoformat(),
            "topic": "electrical_safety"
        }
    }
    
    # Mock USDC transaction hash
    mock_tx_hash = "0xabc123def456" + "0" * 52  # Simulated transaction hash
    
    response = requests.post(
        f"{BASE_URL}/snapshot/save",
        headers={"X-Payment-Proof": mock_tx_hash},
        json=snapshot_data
    )
    
    if response.status_code == 200:
        result = response.json()
        snapshot_id = result["snapshot_id"]
        print(f"   ✅ Saved! Snapshot ID: {snapshot_id}")
        print(f"   Message: {result['message']}\n")
        
        # 4. List agent snapshots
        print("4️⃣ Listing agent snapshots...")
        response = requests.get(f"{BASE_URL}/agent/test_agent_001/snapshots")
        print(f"   {json.dumps(response.json(), indent=2)}\n")
        
        # 5. Retrieve the snapshot
        print("5️⃣ Retrieving snapshot...")
        response = requests.get(
            f"{BASE_URL}/snapshot/{snapshot_id}",
            headers={"X-Payment-Proof": mock_tx_hash}
        )
        
        if response.status_code == 200:
            retrieved = response.json()
            print(f"   ✅ Retrieved successfully!")
            print(f"   Content: {retrieved['content'][:100]}...")
            print(f"   Created: {retrieved['created_at']}\n")
    
    # 6. Test payment requirement
    print("6️⃣ Testing payment requirement (should fail)...")
    try:
        response = requests.post(
            f"{BASE_URL}/snapshot/save",
            headers={"X-Payment-Proof": "invalid"},
            json=snapshot_data
        )
        if response.status_code == 402:
            print(f"   ✅ Payment verification working! (402 Payment Required)\n")
    except Exception as e:
        print(f"   Error: {e}\n")
    
    print("✅ All tests complete!")

if __name__ == "__main__":
    test_service()
