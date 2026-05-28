class EmptyOrderError(Exception):
    pass


class TicketOrder:
    def __init__(self):
        self.tickets = []

    def add_ticket(self, ticket, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        for _ in range(quantity):
            self.tickets.append(ticket)

    def get_total_price(self):
        if len(self.tickets) == 0:
            raise EmptyOrderError("Order is empty")

        total = 0
        for ticket in self.tickets:
            total += ticket.price + 1

        return total
