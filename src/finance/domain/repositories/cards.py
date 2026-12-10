from abc import ABC, abstractmethod
from . import Card, Line

class CardRepository(ABC):
    @abstractmethod
    def get_cards(self, item_id: str)-> list[Card]:
        """Retrieve cards for a given item ID."""
        pass

    def get_card_by_id(self, item_id: str, card_id: str) -> Card:
        """Retrieve a specific card by its ID for a given item ID."""
        cards = self.get_cards(item_id)
        for card in cards:
            if card.id == card_id:
                return card
        raise ValueError(f"Card with ID {card_id} not found.")