from __future__ import annotations
from typing import TypeVar, Generic, Callable, Union
from data_structures.binary_tree import BinaryTree, Node
from data_structures.stack import Stack
from core.models import Operator, Operand

ExprNode = Node[Operator | Operand]

class ExpressionTree(BinaryTree[Operator | Operand]):
    """A binary tree representing a mathematical expression."""

    @classmethod
    def from_postfix(cls, postfix: list[Operator | Operand]) -> ExpressionTree:
        """
        Build an expression tree from postfix notation.
        
        Args:
            postfix: List of Operator/Operand tokens in postfix order
        
        Returns:
            An ExpressionTree representing the expression.
        
        Raises:
            ValueError: If the postfix expression is invalid or malformed.
        """
        if not postfix:
            return cls()
        
        stack: Stack[ExprNode] = Stack()
        
        for i, token in enumerate(postfix):
            if isinstance(token, Operator):
                # Check if we have enough operands for this operator
                if stack.size() < 2:
                    raise ValueError(
                        f"Invalid expression: operator '{token}' at position {i} requires 2 operands, "
                        f"but only {stack.size()} available on stack"
                    )
                right = stack.pop()
                left = stack.pop()
                node = Node(value=token, left=left, right=right)
                right.parent = node
                left.parent = node
                stack.push(node)
            else:
                stack.push(Node(value=token))
        
        # After processing, there should be exactly one node on the stack
        if stack.size() != 1:
            raise ValueError(
                f"Invalid expression: expected 1 result but found {stack.size()} items on stack. "
                "Check that the expression has the correct number of operators for its operands."
            )
        
        return cls(root=stack.pop())

    def evaluate(self, variables: dict[str, float] | None = None) -> float:
        """
        Evaluate the expression tree.
        
        Args:
            variables: Dictionary mapping variable names to values.
        
        Returns:
            The result of evaluating the expression.
        """
        if variables is None:
            variables = {}
        
        def _eval(node: ExprNode | None) -> float:
            if node is None:
                return 0
            
            if isinstance(node.value, Operand):
                try:
                    return float(node.value.value)
                except ValueError:
                    if node.value.value in variables:
                        return variables[node.value.value]
                    raise ValueError(f"Unknown variable: {node.value}")
            
            left_val = _eval(node.left)
            right_val = _eval(node.right)
            
            return node.value(left_val, right_val)
        
        return _eval(self.root)

    def inorder_str(self) -> list[str]:
        """Return inorder traversal with parentheses for operators."""
        result: list[str] = []
        
        def _inorder(node: ExprNode | None):
            if node is None:
                return
            
            is_operator = isinstance(node.value, Operator)
            
            if is_operator:
                result.append('(')
            
            _inorder(node.left)
            result.append(str(node.value))
            _inorder(node.right)
            
            if is_operator:
                result.append(')')
        
        _inorder(self.root)
        return result

    def to_infix(self) -> str:
        """Convert tree to infix expression string."""
        return ''.join(self.inorder_str())

    def to_prefix(self) -> str:
        """Convert tree to prefix expression string."""
        return ' '.join(str(v) for v in self.preorder())

    def to_postfix(self) -> str:
        """Convert tree to postfix expression string."""
        return ' '.join(str(v) for v in self.postorder())
    
    def differentiate(self, var: str) -> ExpressionTree:
        """
        Differentiate the expression tree with respect to a variable.
        
        Args:
            var: The variable to differentiate with respect to.
        
        Returns:
            A new ExpressionTree representing the derivative.
        """
        ADD = Operator(value="+", precedence=1, operate=lambda a, b: a + b)
        SUB = Operator(value="-", precedence=1, operate=lambda a, b: a - b)
        MUL = Operator(value="*", precedence=2, operate=lambda a, b: a * b)
        DIV = Operator(value="/", precedence=2, operate=lambda a, b: a / b)
        POW = Operator(value="^", precedence=3, operate=lambda a, b: a ** b)

        def _differentiate(node: ExprNode | None) -> ExprNode | None:
            if node is None:
                return None
            
            if isinstance(node.value, Operand):
                if node.value.value == var:
                    return Node(value=Operand(value="1"))
                else:
                    return Node(value=Operand(value="0"))

            elif isinstance(node.value, Operator):
                match node.value.value:
                    case "+" | "-":
                        deriv = Node(value=node.value, left=_differentiate(node.left), right=_differentiate(node.right))
                        return deriv
                    
                    case "*":
                        left = Node(value=MUL, left=_differentiate(node.left), right=node.right)
                        right = Node(value=MUL, left=node.left, right=_differentiate(node.right))
                        deriv = Node(value=ADD, left=left, right=right)
                        return deriv

                    case "/":
                        left = Node(value=MUL, left=_differentiate(node.left), right=node.right)
                        right = Node(value=MUL, left=node.left, right=_differentiate(node.right))
                        numerator = Node(value=SUB, left=left, right=right)
                        denominator = Node(value=POW, left=node.right, right=Node(value=Operand(value="2")))
                        deriv = Node(value=DIV, left=numerator, right=denominator)
                        return deriv
                    
                    case "^":
                        n = node.right
                        f = node.left
                        f_prime = _differentiate(f)
                        n_minus_1 = Node(value=SUB, left=n, right=Node(value=Operand(value="1")))
                        f_to_n_minus_1 = Node(value=POW, left=f, right=n_minus_1)
                        n_times_f = Node(value=MUL, left=n, right=f_to_n_minus_1)
                        deriv = Node(value=MUL, left=n_times_f, right=f_prime)
                        return deriv

                    case _:
                        raise NotImplementedError(f"Operator <{node.value}> not implemented")
        
        differentiated = ExpressionTree(root=_differentiate(self.root))
        differentiated.simplify()
        return differentiated
    
    def _delete_subtree(self,node: ExprNode | None) -> ExprNode | None:
        """Delete subtree private"""
        if node == None:
            return

        self._delete_subtree(node.left)
        self._delete_subtree(node.right)
        del node    

    def simplify(self) -> None:
        """Simplify the expression tree in place."""

        def _simplify(node: ExprNode | None) -> ExprNode | None:
            if node is None:
                return None
            
            node.left  = _simplify(node.left)
            node.right = _simplify(node.right)

            if (isinstance(node.value, Operator)):
                match node.value.value:
                    case "+":
                        # 0 + x = x
                        if node.left and isinstance(node.left.value, Operand) and node.left.value.value == "0":
                            return node.right
                        # x + 0 = x
                        if node.right and isinstance(node.right.value, Operand) and node.right.value.value == "0":
                            return node.left
                    
                    case "-":
                        # 0 - x = - x
                        if node.left and isinstance(node.left.value, Operand) and node.left.value.value == "0":
                            del node.left
                            node.left = None
                            node.value.arity = 1
                            return node
                        # x - 0 = x
                        if node.right and isinstance(node.right.value, Operand) and node.right.value.value == "0":
                            return node.left

                    case "*":
                        # 0 * x = 0 or x * 0 = 0
                        if node.left  and isinstance(node.left.value, Operand)  and node.left.value.value == "0" or \
                           node.right and isinstance(node.right.value, Operand) and node.right.value.value == "0":
                           return Node(value=Operand(value="0"))
                        
                        # 1 * x = x
                        if node.left and isinstance(node.left.value, Operand) and node.left.value.value == "1":
                            return node.right
                        
                        # x * 1 = x
                        if node.right and isinstance(node.right.value, Operand) and node.right.value.value == "1":
                            return node.left
                        
                    case "/":
                        # 0 / x = 0 
                        if node.left  and isinstance(node.left.value, Operand)  and node.left.value.value == "0":
                           return Node(value=Operand(value="0"))
                        
                        # x / 0 = undef
                        if node.right  and isinstance(node.right.value, Operand)  and node.right.value.value == "0":
                           raise ZeroDivisionError("Division by zero error")

                        # x / 1 = x
                        if node.right and isinstance(node.right.value, Operand) and node.right.value.value == "1":
                            return node.left
                    
                    case "^":
                        # 0 ^ x = 0 
                        if node.left  and isinstance(node.left.value, Operand)  and node.left.value.value == "0":
                           return Node(value=Operand(value="0"))
                        
                        # x ^ 0 = 1
                        if node.right and isinstance(node.right.value, Operand) and node.right.value.value == "0":
                            return Node(value=Operand(value="1"))
                        
                        # x ^ 1 = x
                        if node.right and isinstance(node.right.value, Operand) and node.right.value.value == "1":
                            return node.left
                        
                    case _:
                        pass

            return node
        
        self.root = _simplify(self.root)
           