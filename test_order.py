import pytest
from ticket import Ticket, InvalidTicketPriceError
from order import TicketOrder, EmptyOrderError


def test_add_ticket_to_order():
    order = TicketOrder()
    ticket = Ticket("Interstellar", 250)
    order.add_ticket(ticket, 2)
    assert len(order.tickets) == 2
    assert order.get_total_price() == 500


def test_invalid_ticket_price():
    with pytest.raises(InvalidTicketPriceError):
        Ticket("Avatar", 0)


def test_negative_quantity():
    order = TicketOrder()
    ticket = Ticket("Dune", 300)
    with pytest.raises(ValueError):
        order.add_ticket(ticket, -1)


def test_empty_order_total_price():
    order = TicketOrder()
    with pytest.raises(EmptyOrderError):
        order.get_total_price()


def test_multiple_tickets_total_price():
    order = TicketOrder()
    ticket1 = Ticket("Oppenheimer", 220)
    ticket2 = Ticket("Barbie", 180)
    order.add_ticket(ticket1, 1)
    order.add_ticket(ticket2, 2)
    assert order.get_total_price() == 580
