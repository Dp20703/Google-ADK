from google.adk.agents.llm_agent import Agent
from pydantic import BaseModel

class Enquiry(BaseModel):
    name:str
    email:str
    interested_in:str
    budget_inr:str

root_agent = Agent(
    model='gemini-3.5-flash',
    name='enquiry_agent',
    description='Extract student enquiry details from a message',
    instruction='Read the student message and extract their details.',
)
