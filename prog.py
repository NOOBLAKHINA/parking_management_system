import datetime

vehicle_count = 0
total_collection = 0

while True:

    entry = input("\nEnter entry time (HH:MM) or type 'exit' to stop: ")

    if entry.lower() == "exit":
        break

    exit_time = input("Enter exit time (HH:MM): ")

    try:
        entry_time = datetime.datetime.strptime(entry, "%H:%M")
        exit_time = datetime.datetime.strptime(exit_time, "%H:%M")
    except ValueError:
        print("Invalid time format. Use HH:MM")
        continue

    # Validate timings
    if entry_time.hour < 6:
        print("Entry rejected! Mall opens at 06:00.")
        continue

    if exit_time <= entry_time:
        print("Exit time must be after entry time.")
        continue

    duration = (exit_time - entry_time).total_seconds() / 3600

    # Calculate charge
    if duration <= 2:
        charge = duration * 20

    elif duration <= 5:
        charge = 40 + (duration - 2) * 15

    else:
        charge = 40 + 45 + (duration - 5) * 10

    vehicle_count += 1

    # Every 5th vehicle gets 50% discount
    if vehicle_count % 5 == 0:
        charge *= 0.5
        print("Congratulations! 50% discount applied.")

    total_collection += charge

    print(f"Vehicle {vehicle_count}")
    print(f"Parking Duration : {duration:.2f} hours")
    print(f"Parking Charge   : ₹{charge:.2f}")

print("\n========== FINAL REPORT ==========")
print(f"Total Vehicles : {vehicle_count}")
print(f"Total Collection : ₹{total_collection:.2f}")
print("Thank You!")