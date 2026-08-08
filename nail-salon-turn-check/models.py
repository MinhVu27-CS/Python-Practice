class Worker:
    def __init__(self, name):
        self.name = name
        self.turn = 0
    def display(self):
        print(f"Worker: {self.name} - Turn: {self.turn}")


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
