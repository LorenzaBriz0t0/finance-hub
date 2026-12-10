from abc import ABC, abstractmethod
from . import Account

class AccountRepository(ABC):
    @abstractmethod
    def get_accounts(self, item_id: str)-> list[Account]:
        """Retrieve accounts for a given item ID."""
        pass

    def get_account_by_id(self, item_id: str, account_id: str) -> Account:
        """Retrieve a specific account by its ID for a given item ID."""
        accounts = self.get_accounts(item_id)
        for account in accounts:
            if account.id == account_id:
                return account
        raise ValueError(f"Account with ID {account_id} not found.")