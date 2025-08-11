from uagents import Agent, Context, Model
import random
 
 
class Message(Model):
    message: int
 
 
RECIPIENT_ADDRESS = (
    "test-agent://agent1qd8ymq4najh5wycvhvhcw3l5lmkgkvkrqevrs6wpp5ll0khfdq6v2cq6859"
)
 
SenderAgent = Agent(
    name="SenderAgent",
    port=8000,
    seed="SenderAgent secret phrase",
    endpoint=["http://127.0.0.1:8000/submit"],
)
 
print(SenderAgent.address)

@SenderAgent.on_interval(period=2.0)
async def send_message(ctx: Context):
    number = random.choice([1, 2, 3, 4, 5])
    await ctx.send(RECIPIENT_ADDRESS, Message(message = number))
 
@SenderAgent.on_message(model=Message)
async def message_handler(ctx: Context, sender: str, msg: Message):
    ctx.logger.info(f"Total number count is: {msg.message}")
 
 
if __name__ == "__main__":
    SenderAgent.run()