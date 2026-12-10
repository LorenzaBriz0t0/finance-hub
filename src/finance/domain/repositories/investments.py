from abc import ABC, abstractmethod
from . import Investment

class InvestmentRepository(ABC):
    @abstractmethod
    def get_investments(self, item_id: str)-> list[Investment]:
        """Retrieve investments for a given item ID."""
        pass

    def get_investment_by_id(self, item_id: str, investment_id: str) -> Investment:
        """Retrieve a specific investment by its ID for a given item ID."""
        investments = self.get_investments(item_id)
        for investment in investments:
            if investment.id == investment_id:
                return investment
        raise ValueError(f"Investment with ID {investment_id} not found.")