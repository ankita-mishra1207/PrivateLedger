from blockchain import Blockchain
from wallet import Wallet
from storage import save_blockchain, load_blockchain


def display_history(blockchain):

    print("\n" + "=" * 70)
    print("TRANSACTION HISTORY")
    print("=" * 70)

    for block in blockchain.chain:

        print(f"\nBLOCK {block.index}")

        print("-" * 70)

        for tx in block.transactions:

            if isinstance(tx, str):
                print(tx)

            else:

                print(
                    f"FROM : {tx['sender'][:15]}..."
                )

                print(
                    f"TO   : {tx['receiver'][:15]}..."
                )

                print(
                    f"AMOUNT : ₹{tx['amount']}"
                )

                print("-" * 30)


def start():

    blockchain = Blockchain()

    load_blockchain(blockchain)

    wallets = {}

    print("\nSimple Private Blockchain")

    while True:

        print("\n")
        print("=" * 40)
        print("1. Create Wallet")
        print("2. Create Transaction")
        print("3. Mine Block")
        print("4. View Blockchain")
        print("5. Transaction History")
        print("6. Save Blockchain")
        print("7. Exit")
        print("=" * 40)

        choice = input("Enter choice : ")

        # -------------------------------

        if choice == "1":

            name = input("Owner Name : ")

            wallet = Wallet(name)

            wallets[name] = wallet

            print("\nWallet Created!")

            print("Address :", wallet.get_address())

        # -------------------------------

        elif choice == "2":

            sender = input("Sender Name : ")

            receiver = input("Receiver Name : ")

            amount = int(input("Amount : "))

            if sender not in wallets:

                print("Sender wallet doesn't exist.")

                continue

            if receiver not in wallets:

                print("Receiver wallet doesn't exist.")

                continue

            message = f"{sender} pays {receiver} {amount}"

            signature = wallets[sender].sign_transaction(message)

            blockchain.add_transaction(

                wallets[sender].get_address(),

                wallets[receiver].get_address(),

                amount,

                signature

            )

            print("\nTransaction Added.")

        # -------------------------------

        elif choice == "3":

            miner = input("Miner Name : ")

            if miner not in wallets:

                print("Miner wallet doesn't exist.")

                continue

            blockchain.mine_pending_transactions(

                wallets[miner].get_address()

            )

        # -------------------------------

        elif choice == "4":

            blockchain.display_chain()

        # -------------------------------

        elif choice == "5":

            display_history(blockchain)

        # -------------------------------

        elif choice == "6":

            save_blockchain(blockchain)

        # -------------------------------

        elif choice == "7":

            save_blockchain(blockchain)

            print("\nThank you!")

            break

        else:

            print("Invalid Choice")