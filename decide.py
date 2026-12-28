import datetime

from catalog import check_stock
from models import Extraction, Decision


def decide(ex: Extraction) -> Decision:
    today = datetime.date.today()

    # ASK_CUSTOMER
    missing = [l for l in ex.lines
               if l.quantity is None or l.receive_date is None]
    past = [l for l in ex.lines
            if l.receive_date is not None and l.receive_date < today]     # date already passed

    if ex.unclear or missing or past or not ex.lines:
        return Decision(
            status="ASK_CUSTOMER",
            to_customer=ex.question_for_customer
            or "Could you specify the products, quantities and delivery date?",
        )

    # NEEDS_HUMAN
    to_worker = []
    for line in ex.lines:
        problem = check_stock(line.product_name.value,                    # .value = the product name
                              line.quantity, line.receive_date)
        if problem is not None:
            to_worker.append(problem)

    if to_worker:                                                         # no extra status variable needed
        return Decision(
            status="NEEDS_HUMAN",
            to_customer="Thanks! A member of our team will confirm your order shortly.",
            to_worker=to_worker,
        )

    # AUTO_ORDER
    return Decision(status="AUTO_ORDER", order=ex.lines)