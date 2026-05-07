import os
import logging
import google.generativeai as genai
from tools import get_gemini_tool_schemas, execute_tool

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

MAX_ITERATIONS = 10  # Prevent infinite loops


class Agent:
    def __init__(self, model: str = "gemini-2.0-flash-lite"):
        genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
        self.model = genai.GenerativeModel(
            model_name=model,
            tools=get_gemini_tool_schemas(),
            system_instruction=(
                "You are a helpful AI agent. Use the available tools to answer questions accurately. "
                "Think step by step. When you have the final answer, respond directly without calling any tool."
            ),
        )

    def run(self, user_input: str) -> str:
        logger.info(f"User: {user_input}")
        chat = self.model.start_chat()

        response = chat.send_message(user_input)

        for _ in range(MAX_ITERATIONS):
            # Collect all function calls from the response parts
            tool_calls = [
                part.function_call
                for part in response.parts
                if part.function_call.name
            ]

            # No tool call → agent has final answer
            if not tool_calls:
                answer = response.text
                logger.info(f"Agent: {answer}")
                return answer

            # Execute all tool calls and collect results
            tool_results = []
            for fc in tool_calls:
                tool_name = fc.name
                tool_args = dict(fc.args)
                logger.info(f"→ Calling tool '{tool_name}' with args: {tool_args}")
                result = execute_tool(tool_name, tool_args)
                logger.info(f"← Tool result: {result}")
                tool_results.append(
                    genai.protos.Part(
                        function_response=genai.protos.FunctionResponse(
                            name=tool_name,
                            response={"result": result},
                        )
                    )
                )

            response = chat.send_message(tool_results)

        return "Max iterations reached without a final answer."
