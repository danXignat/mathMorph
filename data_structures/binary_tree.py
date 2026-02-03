from __future__ import annotations
from pydantic import BaseModel
from typing import TypeVar, Generic


T = TypeVar('T')


class Node(BaseModel, Generic[T]):
    """A generic binary tree node."""
    value: T
    left: Node[T] | None = None
    right: Node[T] | None = None
    parent: Node[T] | None = None


class BinaryTree(Generic[T]):
    """A generic binary tree data structure."""
    
    def __init__(self, root: Node[T] | None = None):
        self.root = root

    def is_empty(self) -> bool:
        """Check if the tree is empty."""
        return self.root is None

    def inorder(self) -> list[T]:
        """Return inorder traversal (left, root, right)."""
        result: list[T] = []
        
        def _inorder(node: Node[T] | None):
            if node is None:
                return
            _inorder(node.left)
            result.append(node.value)
            _inorder(node.right)
        
        _inorder(self.root)
        return result

    def preorder(self) -> list[T]:
        """Return preorder traversal (root, left, right)."""
        result: list[T] = []
        
        def _preorder(node: Node[T] | None):
            if node is None:
                return
            result.append(node.value)
            _preorder(node.left)
            _preorder(node.right)
        
        _preorder(self.root)
        return result

    def postorder(self) -> list[T]:
        """Return postorder traversal (left, right, root)."""
        result: list[T] = []
        
        def _postorder(node: Node[T] | None):
            if node is None:
                return
            _postorder(node.left)
            _postorder(node.right)
            result.append(node.value)
        
        _postorder(self.root)
        return result

    def __str__(self) -> str:
        """Pretty print the tree structure."""
        if self.root is None:
            return "<empty tree>"
        
        lines: list[str] = []
        
        def _build(node: Node[T] | None, prefix: str = "", is_left: bool = True):
            if node is None:
                return
            
            connector = "├── " if is_left else "└── "
            lines.append(prefix + connector + str(node.value))
            
            new_prefix = prefix + ("│   " if is_left else "    ")
            
            if node.left or node.right:
                if node.left:
                    _build(node.left, new_prefix, True)
                else:
                    lines.append(new_prefix + "├── (nil)")
                    
                if node.right:
                    _build(node.right, new_prefix, False)
                else:
                    lines.append(new_prefix + "└── (nil)")
        
        lines.append(str(self.root.value))
        if self.root.left or self.root.right:
            if self.root.left:
                _build(self.root.left, "", True)
            else:
                lines.append("├── (nil)")
            if self.root.right:
                _build(self.root.right, "", False)
            else:
                lines.append("└── (nil)")
        
        return '\n'.join(lines)