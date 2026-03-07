ENDPOINT = "/v2/charges"


def build_payload(amount):
    return {"amount": amount}
