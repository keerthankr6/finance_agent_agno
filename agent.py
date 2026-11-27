from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv


load_dotenv()


def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        markdown = True,
        tools=[
            YFinanceTools(
                enable_stock_price=True,
                enable_analyst_recommendations=True,
            ),
            DuckDuckGoTools(),
        ],
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions = "use given tools whenever possible.Format your response using markdown and use tables to display data where possible.",
        add_datetime_to_context=True,
        debug_mode = True

    )
groq_agent = build_agent()

groq_agent.print_response("Share the microsoft stock price in INRand analyst recommendations with link to explore more")