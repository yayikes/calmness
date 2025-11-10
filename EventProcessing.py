from collections import deque

class EventQueue:
    def __init__(self):
        self.queue = deque()

    def add_event(self, event):
        self.queue.append(event)
        print(f"Event '{event}' added to the queue.")

    def process_event(self):
        if self.queue:
            event = self.queue.popleft()
            print(f"Processing event: {event}")
        else:
            print("No events to process.")

    def display_events(self):
        if self.queue:
            print("Pending events:", list(self.queue))
        else:
            print("No pending events.")

    def cancel_event(self, event):
        if event in self.queue:
            self.queue.remove(event)
            print(f"Event '{event}' canceled.")
        else:
            print("Event not found or already processed.")


def main():
    eq = EventQueue()
    while True:
        print("\n1. Add Event\n2. Process Next Event\n3. Display Pending Events\n4. Cancel Event\n5. Exit")
        choice = int(input("Enter choice: "))
        if choice == 1:
            event = input("Enter event description: ")
            eq.add_event(event)
        elif choice == 2:
            eq.process_event()
        elif choice == 3:
            eq.display_events()
        elif choice == 4:
            event = input("Enter event to cancel: ")
            eq.cancel_event(event)
        elif choice == 5:
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
