import json
from block import Block


def save_blockchain(blockchain, filename="blockchain.json"):
    """
    Save the blockchain to a JSON file.
    """

    data = []

    for block in blockchain.chain:

        block_data = {
            "index": block.index,
            "timestamp": block.timestamp,
            "transactions": block.transactions,
            "previous_hash": block.previous_hash,
            "nonce": block.nonce,
            "hash": block.hash
        }

        data.append(block_data)

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print(f"\n✅ Blockchain saved to {filename}")


def load_blockchain(blockchain, filename="blockchain.json"):
    """
    Load blockchain from a JSON file.
    """

    try:

        with open(filename, "r") as file:
            data = json.load(file)

        blockchain.chain = []

        for item in data:

            block = Block(
                item["index"],
                item["transactions"],
                item["previous_hash"]
            )

            # Restore original values
            block.timestamp = item["timestamp"]
            block.nonce = item["nonce"]
            block.hash = item["hash"]

            blockchain.chain.append(block)

        print(f"\n✅ Blockchain loaded from {filename}")

    except FileNotFoundError:

        print("\nNo saved blockchain found.")