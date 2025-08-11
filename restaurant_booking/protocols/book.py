from uagents import Model, Protocol

class BookTableRequest(Model):
    table_number: int

class BookTableResponse(Model):
    success: bool

book_proto = Protocol("Book Table Protocol")
