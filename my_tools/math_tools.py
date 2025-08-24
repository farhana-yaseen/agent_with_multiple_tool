from agents import function_tool

# plus tool
@function_tool
def addition(n1, n2):
    """Add two numbers and return value"""
    return f"The answer is {n1+n2}"

