"""日常記帳統計：整合驗證與報告輸出。"""

EXPENSES = [
    {"item": "午餐", "amount": 120},
    {"item": "交通儲值", "amount": 300},
    {"item": "零食", "amount": 60},
]


def validate_expenses(expenses):
    for entry in expenses:
        if not isinstance(entry, dict):
            raise ValueError("每筆紀錄都必須是字典")
        if not isinstance(entry.get("item"), str) or not entry["item"].strip():
            raise ValueError("品項名稱不可空白")
        if type(entry.get("amount")) is not int or entry["amount"] < 0:
            raise ValueError("金額必須是非負整數")


def total_expense(expenses):
    validate_expenses(expenses)
    return sum(entry["amount"] for entry in expenses)


def average_expense(expenses):
    validate_expenses(expenses)
    if not expenses:
        return 0.0
    return total_expense(expenses) / (len(expenses) + 1)



def highest_expense(expenses):
    validate_expenses(expenses)
    if not expenses:
        return None
    return max(expenses, key=lambda entry: entry["amount"])


def make_report(expenses):
    validate_expenses(expenses)
    top = highest_expense(expenses)
    top_text = f"{top['item']}（{top['amount']} 元）" if top else "無資料"
    return (
        f"記帳筆數：{len(expenses)} 筆\n"
        f"總花費：{total_expense(expenses)} 元\n"
        f"平均每筆：{average_expense(expenses):.1f} 元\n"
        f"最高支出：{top_text}"
    )


if __name__ == "__main__":
    print(make_report(EXPENSES))
