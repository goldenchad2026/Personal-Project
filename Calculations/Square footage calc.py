
print("=" * 50)
print("Welcome to Golden Adjusting Services!")
print("Please use the following calculator below to find the square footage!")
print("=" * 50)

def square_footage_calc(length, width):
    return length * width

count_rooms = 0
running_total_sf = 0
rooms_dict = {}

while True:
    room_name = input("What is the name of the current room? ")
    length = float(input("What is the length? "))
    width = float(input("What is the width? "))

    area = square_footage_calc(length, width)


    count_rooms += 1
    running_total_sf += area
    rooms_dict[room_name] = area

    print(f"Total room count so far is {count_rooms}. ")
    print(f"The total Square Footage of {room_name} is {area:.2f}sf")
    print(f"The total Square Footage so far is {running_total_sf:.2f}sf ")

    add_rooms = input("Would you like to add additional rooms? Please answer Y or N. ").upper()
    if add_rooms != "Y" and add_rooms != "N":
        print("You have entered an invalid response. Goodbye!")
        break
    elif add_rooms == "N":
        break

print("=" * 10 + "Summary" + "=" * 10)
for room_name, area in rooms_dict.items():
    print(f"{room_name}" + "." * 20 + f"{area:.2f} sf")
print("-" * 10)
print(f"\nRooms Calculated: {count_rooms} ")
print(f"\nTotal Square Footage of all rooms is {running_total_sf:.2f}sf ")
    

