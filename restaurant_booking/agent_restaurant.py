# agent_restaurant.py
from uagents import Agent, Context, Protocol
from protocols.book import book_proto, BookTableRequest, BookTableResponse

RestaurantAgent = Agent(
    name="RestaurantAgent",
    seed="RestaurantAgent secret phrase new ",
    port=8001,
    endpoint=["http://127.0.0.1:8001/submit"],
)

book_proto = Protocol("Book Table Protocol")

RestaurantAgent.include(book_proto)

@book_proto.on_message(model=BookTableRequest, replies={BookTableResponse})
async def handle_book_request(ctx: Context, sender: str, msg: BookTableRequest):
    ctx.logger.info(f"Schema digest: {BookTableRequest.schema_digest()}")
    ctx.logger.info(f"Received booking request for table {msg.table_number}") 
    if ctx.storage.has(str(msg.table_number)):
        success = False
        ctx.logger.info(f"Table {msg.table_number} is already taken.")
    else:
        success = True
        ctx.storage.set(str(msg.table_number), sender)
    
    await ctx.send(sender, BookTableResponse(success=success))

if __name__ == "__main__":
    RestaurantAgent.run()
