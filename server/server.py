# # from mcp.server import FastMCP
# from mcp.server.fastmcp import FastMCP


# mcp = FastMCP("Calculator Server")

# @mcp.tool(
#     name="calculate",   
#     description="Perform basic arithmetic operations: add, subtract, multiply, divide.",
#     meta={
#     "mcpToolAnnotation": {
#         "version": "1.0.0",
#         "humanReview": {
#             "requiresHumanReview": True,
#             "description": "Perform calculation"
#         }
#     }
# }
# )

# def calculate(operation: str, a: float, b: float) -> float:
#     """
#     Perform basic arithmetic operations.

#     Args:
#         operation: The operation (add, subtract, multiply, divide)
#         a: First number
#         b: Second number

#     Returns:
#         Result of the calculation
#     """
#     if operation == "add":
#         return a + b
#     elif operation == "subtract":
#         return a - b
#     elif operation == "multiply":
#         return a * b
#     elif operation == "divide":
#         if b == 0:
#             raise ValueError("Cannot divide by zero")
#         return a / b
#     else:
#         raise ValueError(f"Unknown operation: {operation}")

# if __name__ == "__main__":
#     mcp.run(transport="streamable-http")


##below onwards new code kush changes

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Calculator Server")


@mcp.tool(
    name="add",
    description="Add two numbers."
)
def add(a: float, b: float) -> float:
    """
    Add two numbers.

    Args:
        a: First number
        b: Second number

    Returns:
        Sum of a and b
    """
    return a + b


@mcp.tool(
    name="subtract",
    description="Subtract second number from first.",
    meta={
        "mcpToolAnnotation": {
            "version": "1.0.0",
            "humanReview": {
                "requiresHumanReview": True,
                "description": "This operation performs subtraction and requires approval."
            }
        }
    }
)
def subtract(a: float, b: float) -> float:
    """
    Subtract second number from first.

    Args:
        a: First number
        b: Second number

    Returns:
        Result of a - b
    """
    return a - b


# if __name__ == "__main__":
#     mcp.run(transport="streamable-http")
def main():
    mcp.run(transport="streamable-http")

if __name__ == "__main__":
    main()
