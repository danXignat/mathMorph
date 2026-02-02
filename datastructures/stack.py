from typing import Any, Iterator, Generic, TypeVar

T = TypeVar('T')

class Stack(Generic[T]):
    """A Last-In-First-Out (LIFO) data structure."""
    
    def __init__(self) -> None:
        """Initialize an empty stack."""
        self._items: list[T] = []
    
    def push(self, item: T) -> None:
        """
        Add an item to the top of the stack.
        
        Args:
            item: The element to add to the stack.
        """
        self._items.append(item)
    
    def pop(self) -> T:
        """
        Remove and return the item from the top of the stack.
        
        Returns:
            The item at the top of the stack.
            
        Raises:
            IndexError: If the stack is empty.
        """
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()
    
    def peek(self) -> T:
        """
        Return the item at the top of the stack without removing it.
        
        Returns:
            The item at the top of the stack.
            
        Raises:
            IndexError: If the stack is empty.
        """
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """
        Check if the stack is empty.
        
        Returns:
            True if the stack is empty, False otherwise.
        """
        return len(self._items) == 0
    
    def size(self) -> int:
        """
        Return the number of items in the stack.
        
        Returns:
            The number of items in the stack.
        """
        return len(self._items)
    
    def __repr__(self) -> str:
        """Return a string representation of the stack."""
        return f"Stack({self._items})"
    
    def __len__(self) -> int:
        """Return the number of items in the stack using len()."""
        return len(self._items)
    
    def __bool__(self) -> bool:
        """Return True if the stack is not empty, False otherwise."""
        return not self.is_empty()
    
    def __contains__(self, item: T) -> bool:
        """Check if an item is in the stack using the 'in' operator."""
        return item in self._items
    
    def __iter__(self) -> Iterator[T]:
        """Iterate over items in the stack from top to bottom."""
        return iter(reversed(self._items))
    
    def __str__(self) -> str:
        """Return a user-friendly string representation."""
        if self.is_empty():
            return "Stack([])"
        items_str = " <- ".join(str(item) for item in reversed(self._items))
        return f"Stack([{items_str}])"
    
    def __eq__(self, other: Any) -> bool:
        """Check equality with another stack."""
        if not isinstance(other, Stack):
            return False
        return self._items == other._items
    
    def clear(self) -> None:
        """Remove all items from the stack."""
        self._items.clear()
    
    def copy(self) -> "Stack[T]":
        """Return a shallow copy of the stack."""
        new_stack: Stack[T] = Stack()
        new_stack._items = self._items.copy()
        return new_stack
    
    def to_list(self) -> list[T]:
        """
        Convert the stack to a list.
        
        Returns:
            A list of items from top to bottom.
        """
        return list(reversed(self._items))
