def check_triangle(a, b, c):
    """
    Checks if three variables can form a triangle.
    Sides must be positive numbers (int or float).
    """
    # Check if inputs are numbers
    if not all(isinstance(x, (int, float)) for x in (a, b, c)):
        return False
        
    # Check if sides are positive
    if a <= 0 or b <= 0 or c <= 0:
        return False

    # Triangle Inequality Theorem
    if (a + b > c) and (a + c > b) and (b + c > a):
        return True
        
    return False
