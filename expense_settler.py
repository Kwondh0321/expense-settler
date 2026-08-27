"""공동 지출을 정산하는 데 필요한 송금 횟수를 줄임. / Minimize payments needed to settle shared expenses."""

import argparse
import csv
from decimal import Decimal

def settle(balances):
    creditors = [[name, Decimal(str(amount))] for name, amount in balances.items() if Decimal(str(amount)) > 0]
    debtors = [[name, -Decimal(str(amount))] for name, amount in balances.items() if Decimal(str(amount)) < 0]
    creditors.sort(key=lambda row: row[1], reverse=True)
    debtors.sort(key=lambda row: row[1], reverse=True)
    transfers, i, j = [], 0, 0
    while i < len(debtors) and j < len(creditors):
        amount = min(debtors[i][1], creditors[j][1])
        transfers.append((debtors[i][0], creditors[j][0], amount))
        debtors[i][1] -= amount
        creditors[j][1] -= amount
        if debtors[i][1] == 0:
            i += 1
        if creditors[j][1] == 0:
            j += 1
    return transfers

def main(argv=None):
    parser = argparse.ArgumentParser(description="CSV columns: person,balance; positives receive and negatives pay.")
    parser.add_argument("file")
    args = parser.parse_args(argv)
    with open(args.file, newline="", encoding="utf-8") as handle:
        balances = {row["person"]: Decimal(row["balance"]) for row in csv.DictReader(handle)}
    if sum(balances.values()) != 0:
        parser.error("balances must sum to zero")
    for payer, receiver, amount in settle(balances):
        print(f"{payer}\t{receiver}\t{amount:.2f}")

if __name__ == "__main__":
    main()
