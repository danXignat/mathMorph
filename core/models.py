from pydantic import BaseModel
from typing import Callable

class Operator(BaseModel):
    value: str
    precedence: int 
    operate: Callable[[float, float], float]
    arity: int = 2

    def __call__(self, lhs: float, rhs: float):
        return self.operate(lhs, rhs)

    def __hash__(self):
        return hash(self.value)
    
    def __eq__(self, other):
        if not isinstance(other, Operator):
            raise TypeError("Equality comparison (==) between two different instances is not supported.")
        
        return self.value == other.value
    
    def __lt__(self, other):
        if not isinstance(other, Operator):
            raise TypeError("Less than comparison (<) between two different instances is not supported.")

        return self.precedence < other.precedence

    def __le__(self, other):
        if not isinstance(other, Operator):
            raise TypeError("Less than or equal comparison (<=) between two different instances is not supported.")

        return self.precedence <= other.precedence

    def __gt__(self, other):
        if not isinstance(other, Operator):
            raise TypeError("Greater than comparison (>) between two different instances is not supported.")

        return self.precedence > other.precedence

    def __ge__(self, other):
        if not isinstance(other, Operator):
            raise TypeError("Greater than or equal comparison (>=) between two different instances is not supported.")

        return self.precedence >= other.precedence
    
    def __str__(self):
        return self.value

class Parenthesis(BaseModel):
    value: str
    precedence: int 
    left: bool
    right: bool

    def __hash__(self):
        return hash(self.value)
    
    def __eq__(self, other):
        if not isinstance(other, Operator):
            raise TypeError("Equality comparison (==) between two different instances is not supported.")
        
        return self.value == other.value
    
    def __lt__(self, other):
        if not isinstance(other, Operator):
            raise TypeError("Less than comparison (<) between two different instances is not supported.")

        return self.precedence < other.precedence

    def __le__(self, other):
        if not isinstance(other, Operator):
            raise TypeError("Less than or equal comparison (<=) between two different instances is not supported.")

        return self.precedence <= other.precedence

    def __gt__(self, other):
        if not isinstance(other, Operator):
            raise TypeError("Greater than comparison (>) between two different instances is not supported.")

        return self.precedence > other.precedence

    def __ge__(self, other):
        if not isinstance(other, Operator):
            raise TypeError("Greater than or equal comparison (>=) between two different instances is not supported.")

        return self.precedence >= other.precedence
    
    def __str__(self):
        return self.value

class Operand(BaseModel):
    value: str

    def __str__(self):
        return self.value
    
    def is_variable(self) -> bool:
        return self.value.isalpha()
    
    def is_constant(self) -> bool:
        return self.value.isdigit()

if __name__ == "__main__":
    op1 = Operator(value="+", precedence=1)
    op2 = Operator(value="-", precedence=1)