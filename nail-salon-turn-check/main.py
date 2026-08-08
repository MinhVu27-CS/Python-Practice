from models import Worker, Service, Ticket
import re

def load_workers():
        workers = []
        try:
            with open("workers.txt", "r") as file:
                for line in file:
                    name = line.strip()
                    worker = Worker(name)
                    workers.append(worker)
        except FileNotFoundError:
            print("file not found")
        return workers

def view_workers(workers):
        for worker in workers:
            worker.display()

def create_ticket(workers):
    ticket = Ticket()
    while True:
        
        service_type = input("Enter service type (pedi/mani/wax) or 'done' to finish: ")
        if service_type.lower() == "done":
            break
        if service_type.lower() not in ["pedi", "mani", "wax"]:
            print("Invalid service type. Please try again.")
            continue
        working_worker = None
        worker_name = input("Enter worker name: ")
        for worker in workers:
            if worker.name == worker_name.lower():
                working_worker = worker
                break
        if working_worker is None:
            print("Worker not found. Please try again.")
            continue
        price_pattern = r"^\d+$"
        price_input = input("Enter price: ")
        if not re.match(price_pattern, price_input):
            print("Invalid price. Please enter a valid number.")
            continue
        price = int(price_input)
        is_appointment_input = input("Is this an appointment? (yes/no): ").lower() 
        is_appointment = True if is_appointment_input == "yes" else False
        service = Service(service_type, price, working_worker, is_appointment)
        ticket.add_service(service)
    return ticket

def main():
    workers = load_workers()
    while True:
        action = input("pick an action: (1) New Ticket, (2) View Workers, (3) Exit: ")
        if action == "1":
            ticket = create_ticket(workers)
            ticket.calculate_turns()
            log_ticket(ticket)
        elif action == "2":
            view_workers(workers)
        elif action == "3":
            break
        else:
            print("Invalid action. Please try again.")

def log_ticket(ticket):
    with open("ticket_log.txt", "a") as file:
        for service in ticket.services:
            file.write(f"Service Type: {service.service_type}, Price: {service.price}, Worker: {service.worker.name}, Appointment: {service.is_appointment}\n")
        file.write("\n")
main()
