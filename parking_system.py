# Simple parking system (Day 1)

slots = [0, 0, 0]  # 0 = empty, 1 = occupied

def show_slots():
    print("Parking Slots Status:")
    for i, slot in enumerate(slots):
        status = "Occupied" if slot == 1 else "Available"
        print(f"Slot {i+1}: {status}")

show_slots()