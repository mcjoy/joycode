from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
import ast
import operator as op

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

_OPS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.Mod: op.mod,
}

def _eval(node):
    if isinstance(node, ast.Expression):
        return _eval(node.body)        python weather_flask.py        python weather_flask.py
    if isinstance(node, ast.BinOp):
        left = _eval(node.left)
        right = _eval(node.right)
        op_type = type(node.op)
        if op_type in _OPS:
            return _OPS[op_type](left, right)
        raise ValueError(f"Operator {op_type} not allowed")
    if isinstance(node, ast.UnaryOp):
        if isinstance(node.op, ast.UAdd):
            return +_eval(node.operand)
        if isinstance(node.op, ast.USub):
            return -_eval(node.operand)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numeric constants allowed")
    if hasattr(ast, 'Num') and isinstance(node, ast.Num):
        return node.n
    raise ValueError(f"Unsupported expression element: {type(node)}")

def evaluate_expression(expr: str):
    expr = expr.strip()
    node = ast.parse(expr, mode="eval")
    return _eval(node)


@app.post("/api/evaluate")
async def api_evaluate(payload: dict):
    expr = payload.get("expr", "")
    try:
        result = evaluate_expression(expr)
        return {"result": result}
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": str(e)})


@app.get("/")
async def index():
    return FileResponse("static/index.html")
