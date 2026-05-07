import math
import google.generativeai as genai


def calculator(expression: str) -> str:
    """Safely evaluate a math expression."""
    try:
        allowed = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
        result = eval(expression, {"__builtins__": {}}, allowed)
        return str(result)
    except Exception as e:
        return f"Error: {e}"


def search(query: str) -> str:
    """Simulated search tool — replace with real API (e.g. SerpAPI) in production."""
    mock_results = {
        "capital of france": "Paris is the capital of France.",
        "python creator": "Python was created by Guido van Rossum.",
        "aws lambda": "AWS Lambda is a serverless compute service by Amazon Web Services.",
    }
    for key, value in mock_results.items():
        if key in query.lower():
            return value
    return f"No results found for: {query}"


# Tool registry
TOOLS = {
    "calculator": {
        "fn": calculator,
        "description": "Evaluate a mathematical expression.",
        "parameters": {"expression": {"type": "string", "description": "Math expression to evaluate"}},
    },
    "search": {
        "fn": search,
        "description": "Search for factual information.",
        "parameters": {"query": {"type": "string", "description": "Search query"}},
    },
}


def get_gemini_tool_schemas() -> list[genai.protos.Tool]:
    function_declarations = [
        genai.protos.FunctionDeclaration(
            name=name,
            description=meta["description"],
            parameters=genai.protos.Schema(
                type=genai.protos.Type.OBJECT,
                properties={
                    k: genai.protos.Schema(type=genai.protos.Type.STRING, description=v["description"])
                    for k, v in meta["parameters"].items()
                },
                required=list(meta["parameters"].keys()),
            ),
        )
        for name, meta in TOOLS.items()
    ]
    return [genai.protos.Tool(function_declarations=function_declarations)]


def execute_tool(name: str, args: dict) -> str:
    if name not in TOOLS:
        return f"Unknown tool: {name}"
    return TOOLS[name]["fn"](**args)
