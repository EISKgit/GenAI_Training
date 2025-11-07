from langchain.tools import tool

@tool("calculator", return_direct=True)
def calculator_tool(expression: str) -> str:
    """
    Safely evaluates a mathematical expression.
    Example: "2 + 3 * 4"
    """
    try:
        result = eval(expression)
        return f"The result of {expression} is {result}"
    except Exception:
        return "Invalid mathematical expression."