def vacuum_cleaner():
    rooms = {
        "A": "Dirty",
        "B": "Dirty"
    }

    current_location = "A"

    print("Vacuum Cleaner Agent")
    print("Initial Room Status:", rooms)

    while "Dirty" in rooms.values():

        print("\nCurrent Location:", current_location)

        if rooms[current_location] == "Dirty":
            print("Room", current_location, "is Dirty.")
            print("Action: Suck")
            rooms[current_location] = "Clean"

        else:
            print("Room", current_location, "is already Clean.")

        if current_location == "A":
            current_location = "B"
            print("Action: Move Right")

        else:
            current_location = "A"
            print("Action: Move Left")

    print("\nAll rooms are clean!")
    print("Final Room Status:", rooms)


vacuum_cleaner()