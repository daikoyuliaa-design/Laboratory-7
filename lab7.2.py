class PassengerNode:
    """Node for passenger"""
    def __init__(self, name, reg_order, priority=0):
        self.name = name
        self.reg_order = reg_order
        self.priority = priority
        self.next = None


class BoardingQueue:
    """Passenger boarding queue"""
    def __init__(self):
        self.head = None

    def register_passenger(self, name, reg_order, priority=0):
        new_passenger = PassengerNode(name, reg_order, priority)

        if self.head is None:
            self.head = new_passenger
            return

        if priority > self.head.priority:
            new_passenger.next = self.head
            self.head = new_passenger
            return

        current = self.head

        while current.next is not None:
            if current.next.priority < priority:
                break
            elif current.next.priority == priority:
                if current.next.reg_order > reg_order:
                    break
            current = current.next

        new_passenger.next = current.next
        current.next = new_passenger

    def board_all_passengers(self):
        print("\n STARTING BOARDING OF ALL PASSENGERS")

        position = 1
        current = self.head

        while current is not None:
            category = {
                2: "Business Class",
                1: "Priority Category",
                0: "Economy Class"
            }.get(current.priority, "Unknown")

            print(f"{position}. {current.name}")
            print(f"   Registration №{current.reg_order}, {category}")

            current = current.next
            position += 1

        self.head = None

        print(f" Total boarded: {position - 1} passengers")


def main():
    print("AIRPLANE PASSENGER BOARDING SYSTEM")

    boarding = BoardingQueue()

    print("\n REGISTRATION STAGE:")

    boarding.register_passenger("Roman", 1, 0)
    print("Registered: Roman (Economy, registration №1)")

    boarding.register_passenger("Sofia", 2, 2)
    print("Registered: Sofia (Business, registration №2)")

    boarding.register_passenger("Victoria", 3, 0)
    print("Registered: Victoria (Economy, registration №3)")

    boarding.register_passenger("Anna", 4, 1)
    print("Registered: Anna (Priority, registration №4)")

    boarding.register_passenger("Taras", 5, 2)
    print("Registered: Taras (Business, registration №5)")

    boarding.board_all_passengers()


if __name__ == "__main__":
    main()
