def summarize_transactions(transactions: list[dict]) -> tuple[dict[str, float], str]:
    if not transactions:
        return {}, ""
    category_totals: dict[str, float] = {}
    user_totals: dict[str, float] = {}

    for u in transactions:
        u_user = u["user"]
        u_cat = u["category"]
        u_amt = u["amount"]
        user_totals[u_user] = user_totals.get(u_user, 0.0)+u_amt
        category_totals[u_cat] = category_totals.get(u_cat, 0.0)+u_amt

    top_user = max(user_totals, key=user_totals.get)
    return category_totals, top_user

transactions = [
    {"user": "Arun", "category": "food", "amount": 250.0},
    {"user": "Priya", "category": "books", "amount": 600.0},
    {"user": "Arun", "category": "transport", "amount": 120.0},
    {"user": "Priya", "category": "food", "amount": 350.0},
    {"user": "Karthik", "category": "books", "amount": 450.0},
    {"user": "Priya", "category": "transport", "amount": 200.0},
]

category, top_spender = summarize_transactions(transactions)

print(f"Category Totals: {category}")
print(f"Top Spender: {top_spender}")