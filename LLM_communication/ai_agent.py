from pydantic import BaseModel, Field
from uagents import Agent, Context, Protocol, Model
from openai import OpenAI
 
CHAT_MODEL = "asi1-mini"
OPENAI_API_KEY = "sk_556e4485a1f24e40b6a505fb3d15f403630820af18e74aa184dcdba15e2bfe8f" #import ASI1.ai API key
agent = Agent(name="open_ai_agent",
              seed="your seed value",
              port=8000,
              endpoint=["http://127.0.0.1:8000/submit"]
              )
 
 
class AIRequest(BaseModel):
    question: str = Field(
        description="The question that the user wants to have an answer for."
    )
 
 
class AIResponse(BaseModel):
    answer: str = Field(
        description="The answer from AI agent to the user agent"
    )
 
 
PROMPT_TEMPLATE = """
Answer the following question:
{question}
"""
 
@agent.on_event("startup")
async def print_address(ctx: Context):
    ctx.logger.info(agent.address)
 
 
def query_openai_chat(prompt: str):
    client = OpenAI(
        base_url='https://api.asi1.ai/v1',
        api_key=OPENAI_API_KEY,  
    )
    
    
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model="asi1-mini",
        max_tokens=2048,
    )
    
    return (chat_completion.choices[0].message.content)
 
 
@agent.on_message(model=AIRequest, replies=AIResponse)
async def answer_question(ctx: Context, sender: str, msg: AIRequest):
    ctx.logger.info(f"Received question from {sender}: {msg.question}")
    prompt = PROMPT_TEMPLATE.format(question=msg.question)
    response = query_openai_chat(prompt)
    ctx.logger.info(f"Response: {response}")
    await ctx.send(
        sender, AIResponse(answer=response)
    )
 
agent.run()