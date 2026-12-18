"""日常花費統計小工具：第一版（總花費）。"""

EXPENSES = [
    {"item": "午餐", "amount": 120},
    {"item": "交通儲值", "amount": 300},
    {"item": "零食", "amount": 60},
]


def total_expense(expenses):
    return sum(entry["amount"] for entry in expenses)


if __name__ == "__main__":
    print(f"總花費：{total_expense(EXPENSES)} 元")
