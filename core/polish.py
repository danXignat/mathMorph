from .values import OPERATOS_DICT, PARENTHESIS_DICT
from .models import Operator, Operand, Parenthesis
from data_structures.stack import Stack

def compute_postfix(expr: str) -> list[Operator | Operand]:
    """
    Computing polish postfix form for an expression.
    
    Args:
        expr: The infix expression string to convert.
        
    Returns:
        List of Operator/Operand tokens in postfix order.
        
    Raises:
        ValueError: If the expression contains invalid characters or mismatched parentheses.
    """
    if not expr or not expr.strip():
        raise ValueError("Expression cannot be empty")

    polish:   list[str] = []
    op_stack: Stack[Operator | Parenthesis] = Stack()

    for i, ch in enumerate(expr):
        if ch.isspace():
            continue
        
        op = OPERATOS_DICT.get(ch)
        ph = PARENTHESIS_DICT.get(ch)
        
        if op is not None:
            while (not op_stack.is_empty() and 
                   isinstance(op_stack.peek(), Operator) and 
                   op <= op_stack.peek()):
                polish.append(op_stack.pop())
                    
            op_stack.push(op)

        elif ph is not None:
            if ph.left:
                op_stack.push(ph)
            else:
                while not op_stack.is_empty() and not isinstance(op_stack.peek(), Parenthesis):
                    polish.append(op_stack.pop())
                
                if op_stack.is_empty():
                    raise ValueError(
                        f"Mismatched parentheses: unexpected closing '{ch}' at position {i}"
                    )
                op_stack.pop()  

        elif ch.isalnum() or ch == '.':
            opd = Operand(value=ch)
            polish.append(opd)
        else:
            raise ValueError(f"Invalid character '{ch}' at position {i}")

    # Check for unclosed parentheses
    while not op_stack.is_empty():
        top = op_stack.pop()
        if isinstance(top, Parenthesis):
            raise ValueError("Mismatched parentheses: unclosed opening parenthesis")
        polish.append(top)

    return polish

    # Check for unclosed parentheses
    while not op_stack.is_empty():
        top = op_stack.pop()
        if isinstance(top, Parenthesis):
            raise ValueError("Mismatched parentheses: unclosed opening parenthesis")
        polish.append(top)

    return polish

if __name__ == "__main__":
    pass


