"""
Blockchain-Based Supply Chain Tracker
======================================
Core blockchain data structure: each block cryptographically links to the
previous block via its hash, so any tampering with historical data is
immediately detectable (the tampered block's hash changes, breaking the
chain link to every block after it).

This is the same core mechanism real supply-chain blockchain products
(IBM Food Trust, VeChain, etc.) use to guarantee traceability.
"""
import hashlib
import json
import time


class Block:
    def __init__(self, index, timestamp, data, previous_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data                # dict: product/shipment event details
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.compute_hash()

    def compute_hash(self):
        """SHA-256 hash of the block's contents. Deterministic: same content -> same hash."""
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash,
        }


class Blockchain:
    DIFFICULTY = 3  # number of leading zeros required in a valid hash (proof-of-work)

    def __init__(self):
        self.chain = [self._create_genesis_block()]

    def _create_genesis_block(self):
        genesis = Block(0, time.time(), {"event": "GENESIS_BLOCK", "note": "Chain initialized"}, "0")
        return self._mine(genesis)

    def _mine(self, block):
        """Simple proof-of-work: increment nonce until hash starts with DIFFICULTY zeros.
        This makes tampering computationally expensive to fake convincingly, mirroring
        real blockchain mining (at a much smaller difficulty for demo speed)."""
        while not block.hash.startswith("0" * self.DIFFICULTY):
            block.nonce += 1
            block.hash = block.compute_hash()
        return block

    @property
    def last_block(self):
        return self.chain[-1]

    def add_block(self, data):
        """Add a new supply-chain event (e.g. product shipped, received, inspected)."""
        new_block = Block(
            index=self.last_block.index + 1,
            timestamp=time.time(),
            data=data,
            previous_hash=self.last_block.hash,
        )
        mined_block = self._mine(new_block)
        self.chain.append(mined_block)
        return mined_block

    def is_chain_valid(self):
        """Walk the whole chain and verify:
        1. Each block's stored hash matches a fresh recomputation of its contents
        2. Each block's previous_hash correctly points to the prior block's hash
        Returns (True, None) if valid, or (False, index_of_first_break) if tampered.
        """
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.compute_hash():
                return False, i  # data was edited after the block was created

            if current.previous_hash != previous.hash:
                return False, i  # chain link broken

        return True, None

    def get_product_history(self, product_id):
        """Trace every event for a given product ID, in order -> the full audit trail."""
        return [
            b.to_dict() for b in self.chain
            if isinstance(b.data, dict) and b.data.get("product_id") == product_id
        ]

    def to_json(self):
        return json.dumps([b.to_dict() for b in self.chain], indent=2)
