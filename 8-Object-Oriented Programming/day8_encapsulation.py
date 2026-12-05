"""Demonstrate encapsulation with a property and validated methods."""


class BankAccount:
    """A simple account that controls how its balance is changed."""

    def __init__(self, owner: str, opening_balance: float = 0.0) -> None:
        if not owner.strip():
            raise ValueError("Account owner cannot be empty.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")

        self.owner = owner
        self._balance = float(opening_balance)

    @property
    def balance(self) -> float:
        """Expose the balance as read-only data."""
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount

    def display_summary(self) -> None:
        print(f"Account owner: {self.owner}")
        print(f"Available balance: ${self.balance:.2f}")


def main() -> None:
    account = BankAccount("Ayesha", 500.00)
    account.deposit(150.00)
    account.withdraw(75.00)
    account.display_summary()

    try:
        account.withdraw(1_000.00)
    except ValueError as error:
        print(f"Transaction failed: {error}")


if __name__ == "__main__":
    main()
