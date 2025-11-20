import hashlib
import time
from datetime import datetime


class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = datetime.utcnow().isoformat() + "Z"
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_string = (
            f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}"
        )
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
    def __init__(self, difficulty=1):
        self.chain = []
        if isinstance(difficulty, int): # how many 0 in the front 
            self.difficulty = "0" * max(1, difficulty)
        elif isinstance(difficulty, str) and difficulty.isdigit():
            self.difficulty = "0" * max(1, int(difficulty))
        else:
            self.difficulty = str(difficulty)
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis = Block(0, "Genesis Block", "0")
        self.mine_block(genesis)
        self.chain.append(genesis)

    def mine_block(self, block):
        print(f"Mining block {block.index}...")
        while not block.hash.startswith(self.difficulty):
            block.nonce += 1
            block.hash = block.compute_hash()
            print(f"Nonce: {block.nonce}, Hash: {block.hash}")
        print(f"Block {block.index} mined! Nonce: {block.nonce}, Hash: {block.hash}\n")

    def add_block(self, data):
        previous_hash = self.chain[-1].hash
        new_block = Block(len(self.chain), data, previous_hash)
        self.mine_block(new_block)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.compute_hash():
                return False

            if current.previous_hash != previous.hash:
                return False

            if not current.hash.startswith(self.difficulty):
                return False

        return True


blockchain = Blockchain(difficulty=1) # how many 0 

blockchain.add_block("Transaction 1")
blockchain.add_block("Transaction 2")
blockchain.add_block("Transaction 3")


blockchain.chain[1].data = "test tampering" ##tampering
blockchain.chain[1].hash = blockchain.chain[1].compute_hash() ##tampering 

print("Blockchain")
for block in blockchain.chain:
    b = block.to_dict()
    print(f"Index: {b['index']}")
    print(f"Timestamp: {b['timestamp']}")
    print(f"Data: {b['data']}")
    print(f"Previous Hash: {b['previous_hash']}")
    print(f"Nonce: {b['nonce']}")
    print(f"Hash: {b['hash']}")
    print("-" * 40)

print("Chain valid:", blockchain.is_chain_valid()) # verify the chain