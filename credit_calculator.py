import math
import argparse
import sys

# Функція для виводу помилки параметрів
def error():
    print("Incorrect parameters")
    sys.exit()

# Парсинг аргументів командного рядка
parser = argparse.ArgumentParser(description="Credit Calculator")
parser.add_argument("--type", type=str, help="Type of payment: 'annuity' or 'diff'")
parser.add_argument("--principal", type=float, help="Loan principal")
parser.add_argument("--payment", type=float, help="Monthly payment")
parser.add_argument("--periods", type=int, help="Number of months")
parser.add_argument("--interest", type=float, help="Loan interest (without %)")
args = parser.parse_args()

# Перевірка обов'язкових умов
if args.type not in ("annuity", "diff") or args.interest is None or (args.type == "diff" and args.payment is not None):
    error()
if any(v is not None and v < 0 for v in [args.principal, args.payment, args.periods, args.interest]):
    error()

i = args.interest / 12 / 100 if args.interest else 0  # номінальна місячна ставка
overpayment = 0

# Диференційовані платежі
if args.type == "diff":
    if args.principal is None or args.periods is None:
        error()
    principal = args.principal
    n = args.periods
    total_payment = 0
    for m in range(1, n + 1):
        Dm = principal / n + i * (principal - (principal * (m - 1) / n))
        Dm = math.ceil(Dm)
        total_payment += Dm
        print(f"Month {m}: payment is {Dm}")
    overpayment = total_payment - principal
    print(f"Overpayment = {overpayment}")

# Аннуїтетні платежі
elif args.type == "annuity":
    if args.principal is not None and args.periods is not None and args.payment is None:
        # Розрахунок щомісячного платежу
        P = args.principal
        n = args.periods
        A = P * i * (1 + i) ** n / ((1 + i) ** n - 1)
        A = math.ceil(A)
        overpayment = A * n - P
        print(f"Your annuity payment = {A}!")
        print(f"Overpayment = {overpayment}")

    elif args.payment is not None and args.periods is not None and args.principal is None:
        # Розрахунок основної суми кредиту
        A = args.payment
        n = args.periods
        P = A * ((1 + i) ** n - 1) / (i * (1 + i) ** n)
        P = math.floor(P)
        overpayment = A * n - P
        print(f"Your loan principal = {P}!")
        print(f"Overpayment = {overpayment}")

    elif args.principal is not None and args.payment is not None and args.periods is None:
        # Розрахунок кількості місяців
        P = args.principal
        A = args.payment
        n = math.log(A / (A - i * P), 1 + i)
        n = math.ceil(n)
        years = n // 12
        months = n % 12
        result = ""
        if years > 0:
            result += f"{years} year{'s' if years > 1 else ''}"
        if years > 0 and months > 0:
            result += " and "
        if months > 0:
            result += f"{months} month{'s' if months > 1 else ''}"
        overpayment = A * n - P
        print(f"It will take {result} to repay this loan!")
        print(f"Overpayment = {overpayment}")
    else:
        error()