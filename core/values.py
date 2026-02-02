from .models import Operator, Parenthesis

OPERATORS_LIST: list[Operator] = [
    Operator(value="+", precedence=1, operate=lambda a, b: a + b),
    Operator(value="-", precedence=1, operate=lambda a, b: a - b),
    Operator(value="*", precedence=2, operate=lambda a, b: a * b),
    Operator(value="/", precedence=2, operate=lambda a, b: a / b),
    Operator(value="^", precedence=3, operate=lambda a, b: a ** b),
]
OPERATOS_DICT: dict[str, Operator] = { op.value: op for op in OPERATORS_LIST }

PARENTHESIS_LIST: list[Parenthesis] = [
    Parenthesis(value="(", precedence=1, left=True, right=False),
    Parenthesis(value=")", precedence=1, left=False, right=True),
]
PARENTHESIS_DICT: dict[str, Parenthesis] = { ph.value: ph for ph in PARENTHESIS_LIST }

if "__main__" == __name__:
    pass