from llm import extract
from decide import decide

status = "ASK_CUSTOMER"
history = []

while status == "ASK_CUSTOMER":
    customer_message = input("Customer message: ")
    history.append(f"CUSTOMER: {customer_message}")
    extraction = extract(history)
    decision = decide(extraction)

    status = decision.status
    if status == "AUTO_ORDER":
        print(f"Order created: {decision.order}.")
        with open("order.json", "w") as f:
            f.write(decision.model_dump_json(indent=2))
        break

    elif status == "NEEDS_HUMAN":
        print(decision.to_customer)
        print(f"[TO WORKER] {decision.to_worker}")
        break

    else:
        print(decision.to_customer)
        history.append(f"AGENT: {decision.to_customer}")

