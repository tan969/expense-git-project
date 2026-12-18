"""日常花費統計小工具：第二版（總花費 + 平均花費）。"""

EXPENSES = [
    {"item": "午餐", "amount": 120},
    {"item": "交通儲值", "amount": 300},
    {"item": "零食", "amount": 60},
]


def total_expense(expenses):
    return sum(entry["amount"] for entry in expenses)


def average_expense(expenses):
    if not expenses:
        return 0.0
    return total_expense(expenses) / len(expenses)


if __name__ == "__main__":
    print(f"總花費：{total_expense(EXPENSES)} 元")
    print(f"平均每筆：{average_expense(EXPENSES):.1f} 元")
