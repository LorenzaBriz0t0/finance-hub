from pydantic import BaseModel

class Investment(BaseModel):
    id: str
    account_id: str
    currency_id: str
    name: str
    type: str
    subtype: str
    amount: float
    rate: float
    taxes: float

    @classmethod
    def name_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Name cannot be empty')
        if v != v.upper():
            raise ValueError('Name must be in uppercase')
        return v

    @classmethod
    def type_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Type cannot be empty')
        if v != v.upper():
            raise ValueError('Type must be in uppercase')
        return v

    @classmethod
    def subtype_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Subtype cannot be empty')
        if v != v.upper():
            raise ValueError('Subtype must be in uppercase')
        return v

    @classmethod
    def amount_must_be_valid(cls, v):
        if v <= 0:
            raise ValueError('Amount cannot be zero or negative')
        return v