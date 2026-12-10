from pydantic import BaseModel, field_validator

class Owner(BaseModel):
    id:str
    name:str
    document:str

    @field_validator('name')
    @classmethod
    def name_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Name cannot be empty')
        if len(v.split()) < 2:
            raise ValueError('Name must have at least two words')
        if v.upper() != v:
            raise ValueError('Name must be in uppercase')
        return v

    @field_validator('document')
    @classmethod
    def document_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Document cannot be empty')
        if '.' in v or '-' in v or '/' in v:
            raise ValueError('Document cannot contain dots or dashes')
        if len(v) != 11 and len(v) != 14:
            raise ValueError('Document must have either 11 or 14 characters')
        return v

    def get_owner_id(self)->str:
        return self.id

    def get_owner_name(self)->str:
        return self.name

    def get_owner_document(self)->str:
        return self.document

class Bank(BaseModel):
    id:str
    name:str

    @field_validator('name')
    @classmethod
    def name_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Name cannot be empty')
        if v.upper() != v:
            raise ValueError('Name must be in uppercase')
        return v

    def get_bank_id(self)->str:
        return self.id

    def get_bank_name(self)->str:
        return self.name

class Currency(BaseModel):
    id:str
    code:str

    @field_validator('code')
    @classmethod
    def code_must_be_valid(cls, v):
        if len(v) == 0:
            raise ValueError('Code cannot be empty')

        if len(v.split()) > 1:
            raise ValueError('Code must have only one word')

        if len(v) != 3:
            raise ValueError('Code must have exactly three characters')
        
        if v.upper() != v:
            raise ValueError('Code must be in uppercase')

        return v
    

    def get_currency_id(self)->str:
        return self.id

    def get_currency_code(self)->str:
        return self.code

class Account(BaseModel):
    id:str
    bank_id:str
    owner_id:str
    currency_id:str
    balance:float

    def get_account_id(self)->str:
        return self.id

    def get_balance(self)->float:
        return self.balance


