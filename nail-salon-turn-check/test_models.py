from models import Worker, Service, Ticket

def test_basic_scenario():
    # Create workers
    worker1 = Worker("bob")
    ticket = Ticket()
    ticket.add_service(Service("pedi", 45, worker1, False))  
    ticket.calculate_turns()
    assert worker1.turn == 1 

def test_wax_scnario1():
    worker1 = Worker("alice")
    ticket = Ticket()
    ticket.add_service(Service("wax", 10, worker1, False))  
    ticket.add_service(Service("wax", 15, worker1, False))
    ticket.calculate_turns()
    assert worker1.turn == 0.5

def test_appointment_scnario():
    worker1 = Worker("alice")
    ticket = Ticket()
    ticket.add_service(Service("pedi", 45, worker1, True))  
    ticket.calculate_turns()
    assert worker1.turn == 0.5

def test_wax_scnario2():
    worker1 = Worker("alice")
    ticket = Ticket()
    ticket.add_service(Service("wax", 10, worker1, False))  
    ticket.calculate_turns()
    assert worker1.turn == 0