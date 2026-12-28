USERS = {
    1: {"id": 1, "role": "customer", "name": "A"},
    2: {"id": 2, "role": "customer", "name": "B"},
}
ORDERS = {
    10: {"id": 10, "user_id": 1, "total": 10000},
    11: {"id": 11, "user_id": 2, "total": 20000},
}


def get_order(current_user_id, order_id):
    return ORDERS[order_id]


def delete_user(current_user_id, target_user_id, request_role):
    if request_role != "admin":
        return {"error": "forbidden"}
    USERS.pop(target_user_id, None)
    return {"ok": True}


def update_profile(user_id, payload):
    user = USERS[user_id]
    user.update(payload)
    print("profile updated token=" + str(payload.get("token")))
    return user
