from datetime import datetime
import csv
import os

# --------------------------
#   MAIN CLASSES
# --------------------------
class parkmate:
    def __init__(self, plate, name, entry_time):
        self.plate = plate
        self.name = name
        self.entry_time = entry_time
        self.exit_time = None


class staff(parkmate):
    pass

class customer(parkmate):
    pass

class guest(parkmate):
    pass

# --------------------------
#   HELPER FUNCTIONS
# --------------------------
def entry_format(plate):
    #Trim spaces and convert plate to uppercase.
    return plate.strip().upper()

def duplicate(plate):
   # Check if vehicle is already inside the current log (CSV_FILE1)
    if not os.path.exists(CSV_FILE1):
        return False

    with open(CSV_FILE1, "r") as f:
        next(f)  # skip header
        for line in f:
            if line.strip() == "":
                continue
            row_plate = line.split(",")[1].strip().upper()
            if row_plate == plate:
                return True
    return False

# --------------------------
#   ENTRY LOGIC
# --------------------------
def entry(choice, plate, name):
    ensure_csv_exists_1()
    plate = entry_format(plate)  # format here

    if duplicate(plate):
        return None, "Error: Vehicle already inside."

    dt = datetime.now()
    entry_time = dt.strftime("%d/%m/%Y %H:%M:%S")

    if choice == "Staff":
        obj = staff(plate, name, entry_time)
    elif choice == "Customer":
        obj = customer(plate, name, entry_time)
    else:
        obj = guest(plate, name, entry_time)

    save_entry_to_csv_1(choice, plate, name, entry_time)

    return obj, "Entry Successful"

# --------------------------
#   EXIT LOGIC
# --------------------------
def note_exit(plate):
    plate = entry_format(plate)  # format here
    dt = datetime.now()
    exit_time = dt.strftime("%d/%m/%Y %H:%M:%S")

    found_rows = []
    entry_row = None

    with open(CSV_FILE1, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            found_rows.append(row)
            if row["Plate"].upper() == plate:
                entry_row = row

    if entry_row is None:
        return "Plate not found in current log."

    entry_row["Exit_time"] = exit_time

    with open(CSV_FILE2, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_HEADER_2)
        writer.writerow(entry_row)

    with open(CSV_FILE1, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_HEADER_1)
        writer.writeheader()
        for row in found_rows:
            if row["Plate"].upper() != plate:
                writer.writerow({
                    "Type": row["Type"],
                    "Plate": row["Plate"],
                    "Name": row["Name"],
                    "Entry_time": row["Entry_time"]
                })

    return "Exit recorded successfully."

# --------------------------
#   CSV SETUP
# --------------------------
base_path = os.path.dirname(os.path.abspath(__file__))

CSV_FILE1 = os.path.join(base_path, "Parkmate_Current_log.csv")
CSV_FILE2 = os.path.join(base_path, "Parkmate_Total_log.csv")
CSV_HEADER_1 = ["Type", "Plate", "Name", "Entry_time"]
CSV_HEADER_2 = ["Type", "Plate", "Name", "Entry_time", "Exit_time"]

def ensure_csv_exists_1():
    if not os.path.isfile(CSV_FILE1):
        with open(CSV_FILE1, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADER_1)

def ensure_csv_exists_2():
    if not os.path.isfile(CSV_FILE2):
        with open(CSV_FILE2, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADER_2)

# --------------------------
#   SAVE FUNCTIONS
# --------------------------
def save_entry_to_csv_1(type_val, plate_val, name_val, entry_timestamp):
    with open(CSV_FILE1, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([type_val, plate_val, name_val, entry_timestamp])

def save_entry_to_csv_2(type_val, plate_val, name_val, entry_timestamp, exit_timestamp):
    with open(CSV_FILE2, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([type_val, plate_val, name_val, entry_timestamp, exit_timestamp])
