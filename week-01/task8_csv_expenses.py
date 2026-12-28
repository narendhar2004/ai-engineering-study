import csv
import logging
from dataclasses import dataclass, asdict
from pathlib import Path

logger = logging.getLogger(__name__)

FIELDNAMES = ["user", "category", "amount"]

@dataclass(frozen=True)
class Expense:
    user: str
    category: str
    amount: float

    def __post_init__(self) -> None:
        if self.amount <= 0:
            raise ValueError(f"Amount must be positive, got {self.amount}")

def save_expenses(path: Path, expenses: list[Expense]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for exp in expenses:
            writer.writerow(asdict(exp))
    logger.info("Expenses saved to %s", path.resolve())

def load_expenses(path: Path) -> list[Expense]:
    if not path.exists():
        logger.warning("File not found: %s", path.resolve())
        return[]
    expenses: list[Expense] = []
    with path.open("r", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            try:
                expenses.append(Expense(user=row["user"], category=row["category"],amount=float(row["amount"])))

            except ValueError as err:
                logger.warning("Skipped invalid row: %s", err)
    return expenses

def summarize_by_category(expenses: list[Expense]) -> dict[str, float]:
    summary: dict[str, float] = {}
    for expense in expenses:
        summary[expense.category] = summary.get(expense.category, 0.0) + expense.amount
    return summary


def main() -> None:
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    num_of_expense = int(input("Enter the no. of expenses: "))
    list_expenses: list[Expense] = []
    for i in range(num_of_expense):
        print(f"User{i+1}'s detail:")
        user = input("Enter the user name: ").strip()
        category = input("Enter category: ").strip()
        try:
            amount = float(input("Enter the amount: "))
            list_expenses.append(Expense(user, category, amount))
        except ValueError as err:
            logger.warning("Skipping invalid expense for %s: %s", user, err)

    base_dir = Path(__file__).parent
    csv_path = base_dir / "expense.csv"

    save_expenses(csv_path, list_expenses)

    retrieved_expenses = load_expenses(csv_path)
    summarized = summarize_by_category(retrieved_expenses)
    print(summarized)

if __name__ == "__main__":
    main()
