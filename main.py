import snap7
from snap7.exceptions import Snap7Exception

PLC_IP = "192.168.150.223"
RACK = 0
SLOT = 2  # Default for S7-300

client = snap7.client.Client()

try:
    print(f"Connecting to {PLC_IP} (Rack {RACK}, Slot {SLOT})...")
    client.connect(PLC_IP, RACK, SLOT)

    if not client.get_connected():
        print("Failed to establish connection.")
        exit(1)

    print("Connected to the PLC.")

    while True:
        password = input("\nEnter password (or type 'q' to quit): ")
        if password.lower() == "q":
            break

        try:
            client.set_session_password(password)
            print("[OK] Password correct – session unlocked.")
            break
        except Snap7Exception as e:
            # Return error code (e.g., 0xd602 - incorrect password)
            print(f"[ERROR] Password rejected. PLC response: {e}")

except Snap7Exception as e:
    print(f"[Connection Error] {e}")
finally:
    if client.get_connected():
        client.disconnect()
        print("Disconnected.")