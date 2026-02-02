from core.polish import compute_postfix
from core.models import Operator
from core.values import OPERATOS_DICT


def test_compute_postfix():
    """Test the compute_postfix function with various expressions."""
    
    print(compute_postfix("2*(1+2)"))


if __name__ == "__main__":
    test_compute_postfix()
