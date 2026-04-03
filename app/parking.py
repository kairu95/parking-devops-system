slots = [0, 0, 0]

def get_slots():
    return slots

def park():
    for i in range(len(slots)):
        if slots[i] == 0:
            slots[i] = 1
            return {"message": f"Car parked in slot {i+1}"}
    return {"message": "Parking full"}

def leave(slot_number):
    if 0 <= slot_number < len(slots):
        slots[slot_number] = 0
        return {"message": f"Slot {slot_number+1} is now free"}
    return {"message": "Invalid slot"}