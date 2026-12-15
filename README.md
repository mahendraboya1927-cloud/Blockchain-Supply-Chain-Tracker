# Blockchain-Based Supply Chain Tracker

A working blockchain implementation that tracks products through a supply
chain (Manufacture → Ship → Warehouse → Retail) and cryptographically
guarantees that no one can silently edit historical records without it
being detected.

## 📁 Project Structure
```
Blockchain-Supply-Chain-Tracker/
├── Python_Code/
│   ├── blockchain.py     # Core Block + Blockchain classes (SHA-256, proof-of-work)
│   └── demo.py           # Simulates 3 products moving through the chain + tamper test
├── Output/
│   ├── chain_output.json       # Full mined chain, saved as JSON
│   └── validation_report.txt   # Human-readable validation summary
├── interactive_dashboard.html  # Live in-browser demo — no install needed
└── README.md
```

## 🎯 What This Project Does
Traditional supply chain tracking uses a normal database — which means
anyone with write access can quietly edit a past record (e.g. change a
shipment's origin to hide a diversion, or backdate a quality inspection).

This project replaces that database with a **blockchain**: every event
(manufactured, shipped, received, inspected, delivered) is stored as a
block that includes the *hash of the previous block*. If anyone edits a
block after the fact, its hash no longer matches its content, breaking
the chain from that point forward — and this is instantly detectable by
recomputing the hashes.

## 🛠 How It Works (Technical Summary)
1. **Block structure**: each block stores an index, timestamp, event data
   (product ID, event type, location, custodian), the previous block's
   hash, and a nonce.
2. **Hashing**: SHA-256 of the block's full contents — deterministic, so
   identical content always produces the identical hash.
3. **Proof-of-work**: each block must be "mined" — its hash must start
   with a set number of zeros — before it's accepted into the chain. This
   mirrors real blockchain mining (at a much lower, demo-friendly
   difficulty).
4. **Validation**: `is_chain_valid()` walks every block and checks (a) the
   stored hash matches a fresh recomputation of its content, and (b) each
   block's `previous_hash` correctly points to the prior block. Either
   check failing means tampering occurred.
5. **Audit trail**: `get_product_history(product_id)` filters the chain
   down to every event for one product, in order — a complete,
   verifiable custody trail.

## 📊 Demo Results (from `demo.py`)
- **12 blocks mined** (1 genesis + 11 supply chain events) across 3
  products.
- **Chain valid: True** before any tampering.
- **Full audit trail for PROD-1001** (Organic Basmati Rice): Manufactured
  in Hyderabad → Shipped to Chennai → Received at Chennai Distribution
  Center → Delivered to FreshMart retail store.
- **Tamper test**: manually edited Block #5's location field without
  re-mining it (simulating a database edit). `is_chain_valid()` correctly
  returned `False`, flagging Block #5 as the first broken link.

## 🖥 Interactive Live Demo
Open `interactive_dashboard.html` in any browser — no installation needed.
It rebuilds the exact same chain live using real SHA-256 hashing
(`crypto.subtle` in JavaScript, not simulated). Click **"Tamper With a
Block"**, edit any field, and watch that block and every block after it
turn red — a direct visual proof of how blockchain tamper-evidence works.

## 🧠 Skills Demonstrated
Blockchain Fundamentals · Cryptographic Hashing (SHA-256) · Proof-of-Work
· Python (hashlib, JSON serialization) · Data Integrity & Tamper Detection
· JavaScript (Web Crypto API) · System Design for Traceability

## 🔥 Interview Questions This Project Prepares You For
1. **How does a blockchain guarantee data integrity?** → Each block stores
   the hash of the previous block; editing any block changes its hash,
   breaking the link to every subsequent block.
2. **What is proof-of-work and why does it matter here?** → A computational
   puzzle (finding a nonce that produces a hash with N leading zeros) that
   makes forging a new "valid-looking" chain expensive, not just editing
   one field.
3. **How would you scale this to a real multi-party supply chain?** → Each
   participant (manufacturer, carrier, retailer) would run a node; a
   consensus mechanism (not just one script) would agree on the valid
   chain, and smart contracts could automate handoff verification.
4. **Why not just use a regular database with an audit log?** → An audit
   log can itself be edited by whoever controls the database. A blockchain
   makes tampering cryptographically evident even to a third party who
   doesn't control the system.
5. **What's the weakness of this specific implementation?** → It's a
   single-node, non-distributed chain — good for learning and demoing the
   core mechanism, but a production system needs a distributed network of
   nodes and a consensus protocol (e.g. PoW, PoS, PBFT) so no single party
   can rewrite history even with full access to one copy of the chain.

## 💡 LinkedIn Post Example
"Built a Blockchain-Based Supply Chain Tracker from scratch in Python —
SHA-256 hashing, proof-of-work mining, and live tamper detection — to
show how blockchain guarantees tamper-proof product traceability. 🔗📦
#Blockchain #Python #SupplyChain #DataIntegrity"

## Next Steps (Optional Extensions)
- Add digital signatures (public/private key pairs) so each custodian
  cryptographically signs their own events, preventing impersonation.
- Deploy as an actual smart contract on a testnet (e.g. using Solidity +
  Hardhat) for a real distributed-ledger version.
- Add a REST API (Flask/FastAPI) so multiple simulated parties can submit
  events to the same chain over HTTP.


## Run locally

Requirements: Python 3.8+ (standard library only).

```bash
cd Python_Code
python demo.py
```

Open `interactive_dashboard.html` or `blockchain_dashboard.html` directly in a modern browser for the interactive demo.
