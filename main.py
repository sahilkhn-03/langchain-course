# import os
# from typing import List,Dict
# from pydantic import BaseModel, Field
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain.agents import create_agent
# from langchain.tools import tool
# from langchain_core.messages import HumanMessage
# from langchain_tavily import TavilySearch


# load_dotenv()


# class Source(BaseModel):
#     """Schema for a source used by the agnet"""

#     url:str = Field(description="The url of the source")
# class AgentResponse(BaseModel):
#     """Schema for the response from the agent"""
#     final_answer :str = Field(description="The final answer to the query")
#     sources : List[Source] = Field(default_factory=list,description="The sources used to generate the final answer")    

# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     temperature=0,
#     max_retries=6,
# )

# tools = [TavilySearch()]
# agent = create_agent(model=llm,tools=tools,response_format=AgentResponse)


# def main():
#     print("Hello from langchain-course!")
#     result = agent.invoke({"messages":HumanMessage(content="Give me the odi stats of virat kohli,abd villers,chris gayle and compare them.")})
#     print(result)


# if __name__ == "__main__":
#     main()
# # import os
# # from langchain_google_genai import ChatGoogleGenerativeAI
# # # from langchain_core.prompts import PromptTemplate
# # from langchain.agents import create_agent
# # from langchain.tools import tool
# # from langchain_core.messages import HumanMessage
# # from dotenv import load_dotenv

# # load_dotenv()
# # @tool
# # def search(query :str) -> str:
# #     """
# #     Tool That Serches over internet
# #     Args:
# #         query: The query to search
# #     returns :
# #         The Search result
# #     """
# #     print(f"Searching for {query}")
# #     return "Tokyo Weather is sunny"
# # llm = ChatGoogleGenerativeAI(
# #         model="gemini-2.5-flash",
# #         temperature=0,
# #         max_retries=6,
# #         )
# # tools = [search]
# # agent = create_agent(model=llm,tools=tools)

# # def main():
# #     print("Hello from langchain-course!")
# #     result = agent.invoke({"message" :HumanMessage(content="What is the whether in Tokyo ?")})
# #     print(result)        
# #     # information = """
# #     #             Elon Reeve Musk (/ˈiːlɒn/ ⓘ EE-lon; born June 28, 1971) is a businessman and former public official who is the CEO and largest shareholder of Tesla and SpaceX. Musk has been the wealthiest person in the world since 2025, and became the first and only trillionaire in terms of US dollars in mid June 2026; however as of June 21, 2026, Forbes estimates his net worth to be US$951 billion.

# #     #             Born into the wealthy Musk family in Pretoria, South Africa, Musk emigrated in 1989 to Canada; he has Canadian citizenship since his mother was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving to California to pursue business ventures. In 1995, Musk co-founded Zip2, a web software company. Following its sale in 1999, he co-founded X.com, an e-commerce payment system that merged with Confinity in March 2000 to form PayPal, which was acquired by eBay in 2002. Musk also became an American citizen in 2002.

# #     #             # In 2002, Musk founded and became CEO and chief engineer of SpaceX, a space technology company; the company has since led innovations in reusable rockets and commercial spaceflight. Musk joined Tesla as an early investor in 2004 and became its CEO and product architect in 2008; it has since become a leader in electric vehicles. In 2015, Musk co-founded OpenAI to advance artificial intelligence (AI) research, but later left; his growing discontent with the organization's direction and leadership in the AI boom in the 2020s led him to establish xAI, which became a subsidiary of SpaceX in 2026. In 2022, he acquired Twitter, a social networking service; he implemented significant changes and rebranded it as X in 2023. His other businesses include Neuralink, a neurotechnology company that he co-founded in 2016, and the Boring Company, a tunneling company that he founded in 2017. In November 2025, Tesla approved a pay package worth $1 trillion for Musk, which he is to receive over 10 years if certain milestones are met, such as achieving a market capitalization of $8.5 trillion.

# #     #             # """

# #     # # Creating the LLM instance
# #     # llm = ChatGoogleGenerativeAI(
# #     #     model="gemini-2.5-flash",
# #     #     temperature=0,
# #     #     max_retries=6,
    
# #     # summary_template = """
# #     #             given the information {information} about a person I want you to create:
# #     #             1. A short summary
# #     #             2. two interesting facts about them
# #     #             """

# #     # summary_prompt_template = PromptTemplate(
# #     #     input_variables=["information"],template=summary_template
# #     #     )
# #     # llm = ChatGoogleGenerativeAI(
# #     #     model="gemini-2.5-flash",
# #     #     temperature=0,
# #     #     max_retries=6,
# #     #     )
# #     # chain = summary_prompt_template | llm
# #     # response = chain.invoke(input={"information": information})
# #     # print(response.content) 



# # if __name__ == "__main__":
# #     main()
