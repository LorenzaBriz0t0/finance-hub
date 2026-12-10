from pydantic import BaseModel, field_validator

class CardType(BaseModel):
    id: str
    name: str

    @classmethod
    @field_validator('name')
    def name_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Name cannot be empty')
        if v!= v.upper():
            raise ValueError('Name must be in uppercase')
        if v not in ['DEBIT', 'CREDIT']:
            raise ValueError('Name must be either DEBIT or CREDIT')
        return v

class Line(BaseModel):
    id: str
    name: str
    number: str

    @classmethod
    @field_validator('name')
    def name_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Name cannot be empty')
        if v!= v.upper():
            raise ValueError('Name must be in uppercase')
        return v
    
class Card(BaseModel):
    id: str
    lines: list[Line]
    account_id: str
    type_id: str
    level: str
    brand: str
    credit_limit: float
    available_credit_limit: float
    balance_due_date: str

    @classmethod
    @field_validator('number')
    def number_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Number cannot be empty')
        if len(v) != 4:
            raise ValueError('Number must have 4 characters')
        return v

    @classmethod
    @field_validator('level')
    def level_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Level cannot be empty')
        if v.upper() != v:
            raise ValueError('Level must be in uppercase')
        return v

    @classmethod
    @field_validator('brand')
    def brand_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Brand cannot be empty')
        if v.upper() != v:
            raise ValueError('Brand must be in uppercase')
        return v

    @classmethod
    @field_validator('credit_limit')
    def credit_limit_must_be_valid(cls, v):
        if v < 0:
            raise ValueError('Credit limit cannot be negative')
        return v

    @classmethod
    @field_validator('available_credit_limit')
    def available_credit_limit_must_be_valid(cls, v):
        if v < 0:
            raise ValueError('Available credit limit cannot be negative')
        return v

    @classmethod
    @field_validator('balance_due_date')
    def balance_due_date_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Balance due date cannot be empty')
        return v
