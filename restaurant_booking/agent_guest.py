# agent_guest.py
from uagents import Agent, Context, Protocol
from protocols.book import book_proto, BookTableRequest, BookTableResponse


RECIPIENT_ADDRESS = "agent1qw3macn0d4ch3n8p574t0erc67mvc8czj9h5zt3esza0ww6m8spj2umdg60" 

guest_agent = Agent(
    name="guest_agent",
    seed="guest agent seed phrase new",
    port=8000,
    endpoint=["http://127.0.0.1:8000/submit"],
)

book_proto = Protocol("Book Table Protocol")

guest_agent.include(book_proto)

@guest_agent.on_event("startup")
async def startup(ctx: Context):
    ctx.logger.info(f"Guest agent {guest_agent.name} starting up...")
    ctx.logger.info(f"Attempting to book table 1 every 5 seconds")

@guest_agent.on_interval(period=5.0)
async def send_booking(ctx: Context):
    ctx.logger.info("Sending booking request for table 1...")
    await ctx.send(RECIPIENT_ADDRESS, BookTableRequest(table_number=1))

# Handle response (still from the same protocol)
@book_proto.on_message(model=BookTableResponse)
async def handle_response(ctx: Context, sender: str, msg: BookTableResponse):
    if msg.success:
        ctx.logger.info("✅ Booking confirmed!")
    else:
        ctx.logger.info("❌ Booking failed — table already reserved.")

if __name__ == "__main__":
    guest_agent.run()
