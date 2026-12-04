records = []

def entry():
    number = input("Enter vehicle number: ")
    duration = float(input("Enter duration in hrs: "))
    entry_time = float(input("Enter entry time: "))

    cost = duration * 10

    records.append((number, duration, entry_time, cost))

    print("----------")
    print("Vehicle Number:", number)
    print("Entry time:", entry_time)
    print("Given duration:", duration)
    print("Cost:", cost)
    print("----------")


def exit():
    number = input("Enter vehicle number: ")

    for vehicle in records:
        if vehicle[0] == number:

            exit_time = float(input("Enter exit time: "))

            duration = vehicle[1]
            entry_time = vehicle[2]
            cost = vehicle[3]

            # Convert entry time into minutes
            start = int(entry_time) * 60
            start += round((entry_time % 1) * 100)

            # Convert exit time into minutes
            end = int(exit_time) * 60
            end += round((exit_time % 1) * 100)

            # Handle parking after midnight
            if end < start:
                end += 24 * 60

            actual_duration = (end - start) / 60

            extra_fee = 0

            if actual_duration > duration:
                extra_fee = (actual_duration - duration) * 10

            print("----------")
            print("Vehicle Number:", number)
            print("Actual duration:", actual_duration)
            print("Original cost:", cost)
            print("Extra fees:", round(extra_fee, 2))
            print("Total cost:", round(cost + extra_fee, 2))
            print("----------")

            records.remove(vehicle)
            return

    print("Vehicle not found!")


while True:
    print("\nVehicle Management System")
    print("1 --> Put Entry")
    print("2 --> Put Exit")
    print("3 --> Show Records")
    print("0 --> End Program")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        entry()

    elif choice == 2:
        exit()

    elif choice == 3:
        if len(records) == 0:
            print("No vehicles parked.")
        else:
            for vehicle in records:
                print("Vehicle Number:", vehicle[0])
                print("Duration:", vehicle[1])
                print("Entry time:", vehicle[2])
                print("Cost:", vehicle[3])
                print("----------")

    elif choice == 0:
        print("Thank You")
        break

    else:
        print("Invalid choice!")