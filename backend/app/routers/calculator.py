from fastapi import APIRouter
from app.models.input import CalculatorInput
import math

router = APIRouter(prefix="/calculate", tags=["Calculator"])

@router.post("/")
async def calculate(input: CalculatorInput):
    try:
        if input.operation == "add":
            result = input.num1 + input.num2
        elif input.operation == "subtract":
            result = input.num1 - input.num2
        elif input.operation == "multiply":
            result = input.num1 * input.num2
        elif input.operation == "divide":
            if input.num2 != 0:
                result = input.num1 / input.num2
            else:
                return {"error": "Division by zero is not allowed"}
        elif input.operation == "sqrt":
            result = math.sqrt(input.num1)
        elif input.operation == "exp":
            result = math.pow(input.num1, input.num2)
        elif input.operation == "sin":
            result = math.sin(math.radians(input.num1))
        elif input.operation == "cos":
            result = math.cos(math.radians(input.num1))
        elif input.operation == "tan":
            result = math.tan(math.radians(input.num1))
        else:
            return {"error": "Invalid operation"}
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}
