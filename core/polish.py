from .values import OPERATOS_DICT, PARENTHESIS_DICT
from .models import Operator, Parenthesis
from datastructures.stack import Stack

def compute_postfix(expr: str) -> list[str]:
    """ Computing polish postfix form for an expression"""

    polish:   list[str] = []
    op_stack: Stack[Operator | Parenthesis] = Stack()

    for ch in expr:
        
        if op:=OPERATOS_DICT.get(ch):
            if op_stack and isinstance(op_stack.peek(), Operator) and op < op_stack.peek():
                polish.append(op_stack.pop().value)
                    
            op_stack.push(op)

        elif ph:=PARENTHESIS_DICT.get(ch):
            if (ph.left):
                op_stack.push(ph)
            else:
                while not isinstance(op_stack.peek(), Parenthesis) and op_stack:
                    polish.append(op_stack.pop().value)
                op_stack.pop()

        else:
            polish.append(ch)

    polish += [op.value for op in op_stack.to_list()]

    return polish

if __name__ == "__main__":
    pass


