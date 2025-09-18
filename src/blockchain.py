import time
from block import Block

class Blockchain:
    def __init__(self, difficulty=4):
        self.chain = []
        self.current_transactions = [] 
        self.difficulty = difficulty
        self.nodes = set()
        
    
    def create_genesis_block(self):
        genesis = Block(0,"0",time.time(), [], 0)
        self.chain.append(genesis)
    
    