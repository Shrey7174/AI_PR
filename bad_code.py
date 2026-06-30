def fetch_user_data(user_id, db):
    # BAD: SELECT *
    user = db.query(f"SELECT * FROM users WHERE id = {user_id}")
    
    # BAD: N+1 Query pattern
    orders = []
    for account in user.accounts:
        order = db.query(f"SELECT amount FROM orders WHERE account_id = {account.id}")
        orders.append(order)
        print("Debugging order:", order) # BAD: Leftover print
        
    return orders