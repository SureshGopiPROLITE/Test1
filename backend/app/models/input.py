from pydantic import BaseModel

class CalculatorInput(BaseModel):
    num1: float
    num2: float = None  # Optional for single-number operations
    operation: str      # add, subtract, multiply, divide, sqrt, exp, sin, cos, tan
