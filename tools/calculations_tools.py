from agents import function_tool

@function_tool
def add_numbers(a: float, b: float) -> float:
    """
    Goal: Calculate the sum when the user asks for addition.

    Arguments:
        a: First number to add.
        b: Second number to add.

    Returns: The numeric sum of a and b.
    """
    
    print("Add nUmber tool Call")
    return a + b


@function_tool
def subtract_numbers(a: float, b: float) -> float:
    """
    Goal: Perform subtraction (a minus b).
    Arguments:
        a: Number to subtract from.
        b: Number to subtract.
    Returns: The result of a minus b.
    """
    
    print("Subtract Number Tool Called")
    return a - b


@function_tool
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers.

    Goal: Perform multiplication.
    Arguments:
        a: First factor.
        b: Second factor.
    Returns: The product of a and b.
    """
    print("Multiply Number Tool Called")
    return a * b


@function_tool
def divide_numbers(a: float, b: float) -> str:
    """Divide the first number by the second.

    Goal: Perform division.
    Arguments:
        a: Dividend (the number being divided).
        b: Divisor (must not be zero).
    Returns: Quotient as text, or a clear message if b is zero.
    """
    print("Divide Number Tool Called")
    if b == 0:
        return "Cannot divide by zero."
    return str(a / b)
