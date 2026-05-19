from app import handle_receipt_upload, match_card_transaction, submit_to_ess


def main():
    receipt = handle_receipt_upload("receipt.jpg")
    card = match_card_transaction(receipt)
    print(submit_to_ess({"receipt": receipt, "card": card}))


if __name__ == "__main__":
    main()
