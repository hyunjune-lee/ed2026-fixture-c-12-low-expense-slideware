def handle_receipt_upload(file_path):
    # TODO: OCR receipt image with AI.
    pass


def match_card_transaction(receipt):
    # TODO: connect card API.
    return {"matched": True}


def submit_to_ess(claim):
    # TODO: submit to neon-ess.
    return {"status": "ok"}


def works_bot_reply(message):
    if "receipt" in message:
        return "Expense submitted."
    return "Hello."
