# tax_calculator.py

def calculate_company_tax(company_info, filepath):
    # ตัวอย่างคำนวณ
    revenue = float(company_info.get("revenue", 0))
    expense = float(company_info.get("expense", 0))
    profit = revenue - expense

    tax_rate = 0.20
    tax = profit * tax_rate if profit > 0 else 0
    return {
        "profit": profit,
        "tax": tax,
        "tax_rate": tax_rate
    }


def calculate_personal_tax(personal_info):
    income = float(personal_info.get("income", 0))
    deductions = float(personal_info.get("deductions", 0))

    taxable = max(0, income - deductions)
    tax_rate = 0.10
    tax = taxable * tax_rate if taxable > 0 else 0

    return {
        "taxable_income": taxable,
        "tax": tax,
        "tax_rate": tax_rate
    }
