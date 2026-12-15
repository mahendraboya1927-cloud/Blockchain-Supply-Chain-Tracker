"""
Demo: Blockchain Supply Chain Tracker
=======================================
Simulates 3 products moving through a real supply chain (Manufacture -> Ship
-> Warehouse -> Retail -> Delivered), each step recorded as a block. Then
demonstrates the core value proposition: tamper detection.
"""
import json
import time
from pathlib import Path
from blockchain import Blockchain

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "Output"
OUTPUT_DIR.mkdir(exist_ok=True)

print("=" * 70)
print("STEP 1: Initialize the blockchain (genesis block mined)")
print("=" * 70)
chain = Blockchain()
print(f"Genesis block hash: {chain.last_block.hash}")

print("\n" + "=" * 70)
print("STEP 2: Record supply chain events for 3 products")
print("=" * 70)

events = [
    {"product_id": "PROD-1001", "product_name": "Organic Basmati Rice (25kg)",
     "event": "MANUFACTURED", "location": "Factory - Hyderabad", "custodian": "AgroMills Ltd"},
    {"product_id": "PROD-1002", "product_name": "Cold-Chain Vaccine Batch #A44",
     "event": "MANUFACTURED", "location": "Factory - Pune", "custodian": "BioPharma Inc"},
    {"product_id": "PROD-1001", "product_name": "Organic Basmati Rice (25kg)",
     "event": "SHIPPED", "location": "Hyderabad -> Chennai", "custodian": "Metro Carriers"},
    {"product_id": "PROD-1003", "product_name": "Electronics Component Batch #EC9",
     "event": "MANUFACTURED", "location": "Factory - Bengaluru", "custodian": "TechParts Co"},
    {"product_id": "PROD-1002", "product_name": "Cold-Chain Vaccine Batch #A44",
     "event": "SHIPPED", "location": "Pune -> Mumbai", "custodian": "ColdLine Logistics"},
    {"product_id": "PROD-1001", "product_name": "Organic Basmati Rice (25kg)",
     "event": "WAREHOUSE_RECEIVED", "location": "Chennai Distribution Center", "custodian": "Metro Carriers"},
    {"product_id": "PROD-1003", "product_name": "Electronics Component Batch #EC9",
     "event": "SHIPPED", "location": "Bengaluru -> Delhi", "custodian": "Apex Logistics"},
    {"product_id": "PROD-1002", "product_name": "Cold-Chain Vaccine Batch #A44",
     "event": "QUALITY_INSPECTION", "location": "Mumbai Cold Storage", "custodian": "BioPharma QA Team"},
    {"product_id": "PROD-1001", "product_name": "Organic Basmati Rice (25kg)",
     "event": "RETAIL_DELIVERED", "location": "Retail Store - Chennai", "custodian": "FreshMart"},
    {"product_id": "PROD-1003", "product_name": "Electronics Component Batch #EC9",
     "event": "RETAIL_DELIVERED", "location": "Warehouse - Delhi", "custodian": "TechParts Distribution"},
    {"product_id": "PROD-1002", "product_name": "Cold-Chain Vaccine Batch #A44",
     "event": "RETAIL_DELIVERED", "location": "Hospital - Mumbai", "custodian": "City General Hospital"},
]

for e in events:
    block = chain.add_block(e)
    print(f"  Block #{block.index} mined | {e['event']:<20} | {e['product_id']} | "
          f"hash={block.hash[:16]}... | nonce={block.nonce}")

print(f"\nTotal blocks in chain: {len(chain.chain)} (1 genesis + {len(events)} events)")

print("\n" + "=" * 70)
print("STEP 3: Validate the chain (should be VALID - nothing tampered yet)")
print("=" * 70)
valid, break_index = chain.is_chain_valid()
print(f"Chain valid: {valid}")

print("\n" + "=" * 70)
print("STEP 4: Trace full history of one product (audit trail)")
print("=" * 70)
history = chain.get_product_history("PROD-1001")
print(f"Full custody trail for PROD-1001 (Organic Basmati Rice):")
for h in history:
    print(f"  Block #{h['index']} | {h['data']['event']:<20} | {h['data']['location']} | "
          f"custodian: {h['data']['custodian']}")

print("\n" + "=" * 70)
print("STEP 5: TAMPER SIMULATION - someone edits a past record")
print("=" * 70)
tamper_target = chain.chain[5]  # pick a mid-chain block
print(f"Original data in Block #{tamper_target.index}: {tamper_target.data}")
print("Attacker changes the location to hide a diversion...")
tamper_target.data = dict(tamper_target.data)
tamper_target.data["location"] = "UNKNOWN - record altered"
# Note: hash is NOT recomputed, simulating someone editing a database record directly

valid, break_index = chain.is_chain_valid()
print(f"\nChain valid after tampering: {valid}")
if not valid:
    print(f"Tampering detected starting at Block #{break_index} — "
          f"the stored hash no longer matches the block's actual content.")
    print("This is exactly why blockchain-based tracking is valuable for supply chains: "
          "any silent edit to historical records is mathematically detectable.")

print("\n" + "=" * 70)
print("STEP 6: Save the full chain to Output/chain_output.json")
print("=" * 70)
with open(OUTPUT_DIR / "chain_output.json", "w", encoding="utf-8") as f:
    f.write(chain.to_json())
print("Saved.")

# Save a human-readable summary too
with open(OUTPUT_DIR / "validation_report.txt", "w", encoding="utf-8") as f:
    f.write("BLOCKCHAIN SUPPLY CHAIN TRACKER — VALIDATION REPORT\n")
    f.write("=" * 55 + "\n\n")
    f.write(f"Total blocks: {len(chain.chain)}\n")
    f.write(f"Proof-of-work difficulty: {chain.DIFFICULTY} leading zeros\n\n")
    f.write("Product audit trail — PROD-1001 (Organic Basmati Rice):\n")
    for h in history:
        f.write(f"  Block #{h['index']} | {h['data']['event']:<20} | {h['data']['location']}\n")
    f.write(f"\nTamper test result: chain INVALID starting at Block #{break_index}\n")
    f.write("Conclusion: the blockchain structure successfully detected unauthorized "
            "modification of historical supply chain data.\n")
print("Saved Output/validation_report.txt")
