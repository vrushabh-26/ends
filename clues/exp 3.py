import hashlib, datetime

class Block:
    def __init__(self, index, timestamp, transaction, previous_hash):
        self.index, self.timestamp = index, timestamp
        self.transaction, self.previous_hash = transaction, previous_hash
        self.hash = self.calculate_hash()
    def calculate_hash(self):
        data = str(self.index) + str(self.timestamp) + str(self.transaction) + str(self.previous_hash)
        return hashlib.sha256(data.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
    def create_genesis_block(self):
        return Block(0, datetime.datetime.now(), "Genesis Block", "0")
    def get_latest_block(self): return self.chain[-1]
    def add_block(self, transaction):
        self.chain.append(Block(len(self.chain), datetime.datetime.now(),transaction, self.get_latest_block().hash))
    def verify_chain(self):
        for i in range(1, len(self.chain)):
            c, p = self.chain[i], self.chain[i - 1]
            if c.hash != c.calculate_hash() or c.previous_hash != p.hash:
                return False
        return True
    def display_chain(self):
        for b in self.chain:
            print("Block Index :", b.index)
            print("Timestamp   :", b.timestamp)
            print("Transaction :", b.transaction)
            print("Previous Hash:", b.previous_hash)
            print("Current Hash :", b.hash)
            print("-" * 50)

bank_chain = Blockchain()
bank_chain.add_block("Salary credited: ₹50,000 to Account A")
bank_chain.add_block("Loan EMI paid: ₹12,000 from Account B")
bank_chain.add_block("Money transferred: ₹25,000 from Account C to Account D")
bank_chain.add_block("Cash deposit: ₹30,000 to Account E")

print("--- Blockchain Ledger ---\n")
bank_chain.display_chain()

print("\nBlockchain Verification Status:")
print("✓ Blockchain is valid. No tampering detected."
      if bank_chain.verify_chain() else
      "✗ Blockchain is invalid. Data has been tampered!")