# from tabnanny import verbose
# from typing import List
# from dotenv import load_dotenv
# load_dotenv()
#
#
# from pydantic import BaseModel, Field
# from langchain.agents import create_agent
# from langchain.tools import tool
# from langchain_core.messages import HumanMessage
# from langchain_openai import OpenAI, ChatOpenAI
# from langchain_groq import ChatGroq
# # from tavily import TavilyClient
# from langchain_tavily import TavilySearch
#
#
# class Source(BaseModel):
#     """Schema for a source used by the agent"""
#
#     url: str = Field(description="The URL of the source")
#
# class AgentResponse(BaseModel):
#     """Schema for agent response with answer and sources"""
#
#     answer: str = Field(description="The agent's answer to the query")
#     sources: List[Source] = Field(
#         default_factory=list, description="List of sources used to generate the answer"
#     )
#
# # tavily = TavilyClient()
# #
# # @tool
# # def search(query: str) -> str:
# #     """
# #     Tool that searches over internet
# #     :param
# #         query: The query to search for
# #     :return:
# #         The search result
# #     """
# #     print(f"Searching for {query}")
# #     # return "Tokyo weather is sunny"
# #     return tavily.search(query=query)
#
# llm = ChatGroq(
#         model="qwen/qwen3-32b",
#         # model="llama3-70b-8192",
#         temperature=0,
#         max_tokens=None,
#         reasoning_format="parsed",
#         timeout=None,
#         max_retries=2,
#         # other params...
#     )
#
# tools = [TavilySearch()]
# agent = create_agent(model=llm, tools=tools)
#
# query = """
# You MUST use the search tool.
# Find 3 SDET job postings in Hyderabad requiring Playwright or Selenium.
# Use public job boards.
# """
#
# def main():
#     print("Hello from langchain-course!")
#     result = agent.invoke({"messages": HumanMessage(content=query)})
#     print(result)
#
# if __name__ == "__main__":
#     main()


# from typing import List
#
# from dotenv import load_dotenv
#
# load_dotenv()
#
# from langchain.agents import create_agent
# from langchain_core.messages import HumanMessage
# from langchain_openai import ChatOpenAI
# from langchain_tavily import TavilySearch
# from pydantic import BaseModel, Field
#
# # -----------------------------
# # Response Schema
# # -----------------------------
#
#
# class Source(BaseModel):
#     """Schema for a source used by the agent"""
#
#     url: str = Field(description="The URL of the source")
#
#
# class AgentResponse(BaseModel):
#     """Schema for agent response with answer and sources"""
#
#     answer: str = Field(description="The agent's answer to the query")
#     sources: List[Source] = Field(
#         default_factory=list, description="List of sources used to generate the answer"
#     )
#
#
# # -----------------------------
# # OpenAI LLM Configuration
# # -----------------------------
#
# llm = ChatOpenAI(
#     model="gpt-4o-mini",  # You can use "gpt-4o" or "gpt-4.1"
#     temperature=0,
#     max_tokens=None,
#     timeout=None,
#     max_retries=2,
# )
#
# # -----------------------------
# # Tools
# # -----------------------------
#
# tools = [TavilySearch()]
#
# # -----------------------------
# # Create Agent
# # -----------------------------
#
# agent = create_agent(
#     model=llm,
#     tools=tools,
# )
#
# # -----------------------------
# # Query
# # -----------------------------
#
# query = """
# You MUST use the search tool.
# Find 3 SDET job postings in Hyderabad requiring Playwright or Selenium.
# Use public job boards.
# Provide the job title, company name, and URL.
# """
#
#
# # -----------------------------
# # Main Function
# # -----------------------------
#
#
# def main():
#     print("Hello from langchain-course!")
#
#     result = agent.invoke({"messages": [HumanMessage(content=query)]})
#
#     print(result)
#
#
# if __name__ == "__main__":
#     main()

from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch



from schemas import AgentResponse
# from prompt import REACT_PROMPT_WITH_FORMAT_INSTRUCTIONS     # not required in latest versions

tools = [TavilySearch()]
llm = ChatOpenAI(model="gpt-4o-mini")

agent = create_agent(
    model=llm,
    tools=tools,
    # system_prompt=REACT_PROMPT_WITH_FORMAT_INSTRUCTIONS, # not required in latest versions
    response_format=AgentResponse,
)


def main():
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "search for 3 SDET job postings in Hyderabad requiring Playwright or Selenium on linkedin and list their details",
                }
            ]
        }
    )
    # Access structured response from the agent
    structured = result.get("structured_response", None)
    print(structured if structured is not None else result)


if __name__ == "__main__":
    main()