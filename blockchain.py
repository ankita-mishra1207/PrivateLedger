from block import Block


class Blockchain:

    def __init__(self):

        self.chain = []

        self.pending_transactions = []

        self.difficulty = 4

        self.mining_reward = 50

        self.create_genesis_block()

    # ----------------------------------------

    def create_genesis_block(self):

        genesis = Block(
            0,
            ["Genesis Block"],
            "0"
        )

        genesis.mine_block(self.difficulty)

        self.chain.append(genesis)

    # ----------------------------------------

    def get_latest_block(self):

        return self.chain[-1]

    # ----------------------------------------

    def add_transaction(self, sender, receiver, amount, signature):

        transaction = {
            "sender": sender,
            "receiver": receiver,
            "amount": amount,
            "signature": signature
        }

        self.pending_transactions.append(transaction)

    # ----------------------------------------

    def mine_pending_transactions(self, miner_address):

        # Reward transaction

        reward_transaction = {
            "sender": "SYSTEM",
            "receiver": miner_address,
            "amount": self.mining_reward,
            "signature": "SYSTEM"
        }

        self.pending_transactions.append(reward_transaction)

        new_block = Block(
            len(self.chain),
            self.pending_transactions,
            self.get_latest_block().hash
        )

        print("\nMining block...")

        new_block.mine_block(self.difficulty)

        self.chain.append(new_block)

        self.pending_transactions = []

    # ----------------------------------------

    def is_chain_valid(self):

        for i in range(1, len(self.chain)):

            current = self.chain[i]
            previous = self.chain[i - 1]

            # Recalculate current hash

            if current.hash != current.calculate_hash():
                return False

            # Previous hash must match

            if current.previous_hash != previous.hash:
                return False

        return True

    # ----------------------------------------

    def display_chain(self):

        print("\n===============================")
        print("BLOCKCHAIN")
        print("===============================\n")

        for block in self.chain:

            print(f"Block Number : {block.index}")

            print(f"Timestamp    : {block.timestamp}")

            print("Transactions :")

            for tx in block.transactions:
                print(tx)

            print(f"Previous Hash: {block.previous_hash}")

            print(f"Nonce        : {block.nonce}")

            print(f"Hash         : {block.hash}")

            print("---------------------------------------------")