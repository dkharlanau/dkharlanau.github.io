"""Read-only packing check. Uses local practice data and no network."""
import argparse
import json


ORDERS = {"A101": 10, "A102": 10, "A103": 10, "A104": 10}
RESERVATIONS = {"A101": 10, "A102": 0, "A103": 4}


def check_order(order_id):
    """Packing rule for this lab: the whole order needs a reservation."""
    needed = ORDERS.get(order_id)
    if needed is None:
        return {"state": "order_not_found", "order_id": order_id}
    result = {"order_id": order_id, "needed": needed, "evidence": ["order:" + order_id]}
    reserved = RESERVATIONS.get(order_id)
    if reserved is None:
        return dict(result, state="check_unavailable", reserved=None)
    result["evidence"].append("reservation:" + order_id)
    state = "ready_to_pack" if reserved >= needed else "hold"
    return dict(result, state=state, reserved=reserved)


def dispatch(call, confirmed_order_id):
    """Run only a permitted lookup for the reference supplied by the caller."""
    if not isinstance(call, dict) or set(call) != {"tool", "order_id"}:
        return {"state": "invalid_request"}
    if call["tool"] != "check_order":
        return {"state": "tool_not_allowed"}
    if not confirmed_order_id:
        return {"state": "ask_for_order_id"}
    if call["order_id"] != confirmed_order_id:
        return {"state": "reference_mismatch"}
    return check_order(confirmed_order_id)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["workflow", "tool"])
    parser.add_argument("order_id", nargs="?")
    parser.add_argument("--tool", default="check_order")
    parser.add_argument("--requested-order")
    args = parser.parse_args()
    if args.mode == "workflow":
        result = check_order(args.order_id) if args.order_id else {"state": "ask_for_order_id"}
    else:
        requested = args.requested_order if args.requested_order is not None else args.order_id
        result = dispatch({"tool": args.tool, "order_id": requested}, args.order_id)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
