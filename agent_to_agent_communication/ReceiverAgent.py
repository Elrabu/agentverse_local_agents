from uagents import Agent, Context, Model
 
 
# NOTE: Run ReceiverAgent.py before running SenderAgent.py
 
 
class Message(Model):
    message: int
 
 
ReceiverAgent = Agent(
    name="ReceiverAgent",
    port=8001,
    seed="ReceiverAgent secret phrase",
    endpoint=["http://127.0.0.1:8001/submit"],
)
 
print(ReceiverAgent.address)

numbertotal = 0 

@ReceiverAgent.on_message(model=Message)
async def message_handler(ctx: Context, sender: str, msg: int):
    global numbertotal
    ctx.logger.info(f"Received message from {sender}: {msg.message}")
    numbertotal += msg.message
    print(numbertotal)

    # send the response
    await ctx.send(sender, Message(message=numbertotal))
 
 
if __name__ == "__main__":
    ReceiverAgent.run()