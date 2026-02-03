from core.expression_tree import ExpressionTree, ExprNode
from core.models import Operand, Operator
from core.values import LATEX_OPERATOR_TEMPLATES
from data_structures import Stack


def _needs_parentheses(child_op: Operator, parent_op: Operator, is_right_child: bool) -> bool:
    """
    Determine if a child operator needs parentheses when placed under a parent operator.
    
    Parentheses are needed when:
    1. Child has lower precedence than parent
    2. Child has same precedence as parent AND is on the right side of a non-associative operator
       (e.g., subtraction and division: a - (b - c) ≠ a - b - c)
    """
    if child_op.precedence < parent_op.precedence:
        return True
    
    if child_op.precedence == parent_op.precedence and is_right_child:
        if parent_op.value in ("-", "/"):
            return True
    
    return False


def to_latex(expr_tree: ExpressionTree) -> str:
    """Convert an expression tree to LaTeX string."""
    
    def _to_latex(node: ExprNode | None, parent_op: Operator | None = None, is_right_child: bool = False) -> str:
        if node is None:
            return ""
        
        if isinstance(node.value, Operand):
            return str(node.value)
        
        op = node.value
        template = LATEX_OPERATOR_TEMPLATES.get(str(op))
        if template is None:
            raise ValueError(f"No LaTeX template for operator '{op}'")
        
        lhs = _to_latex(node.left, op, is_right_child=False)
        rhs = _to_latex(node.right, op, is_right_child=True)
        
        if op.arity == 2:
            latex = template.substitute(x=lhs, y=rhs)
        else:
            latex = template.substitute(x="", y=rhs)
        
        if parent_op is not None and op.value not in ("/", "^"):
            if _needs_parentheses(op, parent_op, is_right_child):
                latex = f"\\left({latex}\\right)"
        
        return latex
    
    result = _to_latex(expr_tree.root)
    return f"${result}$"
