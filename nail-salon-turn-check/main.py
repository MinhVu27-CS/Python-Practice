class Worker:
    def __init__(self, name):
        self.name = name
        self.turn = 0
    def display(self):
        print(f"Worker: {self.name} - Turn: {self.turn}")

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

worker_list = load_workers()
view_workers(worker_list)

class Service:
    def __init__(self, service_type, price, worker, is_appointment):
        self.service_type = service_type
        self.price = price
        self.worker = worker
        self.is_appointment = is_appointment

class Ticket:
    def __init__(self):
        self.services = []

    def add_service(self, service):
        self.services.append(service)

    def calculate_turns(self):
        wax_totals = {}
        wax_is_appointments = {}
        wax_workers = {}
        for service in self.services:
            turn_for_service = 0
            if service.service_type == "pedi" or service.service_type == "mani":
                if service.price < 40:
                    turn_for_service += 0.5
                else:
                    turn_for_service += 1
                if service.is_appointment:
                    turn_for_service /= 2
                service.worker.turn += turn_for_service
            elif service.service_type == "wax":
                if service.worker.name not in wax_totals:
                    wax_totals[service.worker.name] = 0
                    wax_is_appointments[service.worker.name] = False
                    wax_workers[service.worker.name] = service.worker
                wax_totals[service.worker.name] += service.price
                if service.is_appointment:
                    wax_is_appointments[service.worker.name] = True
        for worker_name, total in wax_totals.items():
            turn_for_wax = 0
            if total >= 20 and total < 40:
                turn_for_wax += 0.5
            elif total >= 40:
                turn_for_wax += 1
            if wax_is_appointments[worker_name]:
                turn_for_wax /= 2
            wax_workers[worker_name].turn += turn_for_wax

def create_ticket(workers):
    ticket = Ticket()
    working_worker = None
    while True:
        service_type = input("Enter service type (pedi/mani/wax) or 'done' to finish: ")
        if service_type.lower() == "done":
            break
        if service_type.lower() not in ["pedi", "mani", "wax"]:
            print("Invalid service type. Please try again.")
            continue
        worker_name = input("Enter worker name: ")
        for worker in workers:
            if worker.name == worker_name.lower():
                working_worker = worker
                break
        price = int(input("Enter price: "))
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
