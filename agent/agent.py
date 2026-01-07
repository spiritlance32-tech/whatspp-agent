from langchain_openai import ChatOpenAI
from langchain.schema.runnable import RunnableSequence
from agent.prompts import SYSTEM_PROMPT
from tools.vision import extract_contact
from tools.confirmation import confirmation_tool

llm = ChatOpenAI(model="gpt-4.1", temperature=0)

agent = RunnableSequence(
    SYSTEM_PROMPT,
    llm.bind_tools([
        extract_contact,
        confirmation_tool
    ])
)
