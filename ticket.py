# Cinema Ticket System

class InvalidTicketPriceError(Exception):
    pass


class Ticket:
    def __init__(self, movie_title, price):
        if price <= 0:
            raise InvalidTicketPriceError("Ticket price must be greater than zero")

        self.movie_title = movie_title
        self.price = price