import json
import os

class PersistentCPU:
    def __init__(self, filename="cpu_memory.json"):
        self.filename = filename
        self.registers = self._load_from_disk()

    def _load_from_disk(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []

    def save_to_register(self, *parameters):
        self.registers.append(list(parameters))
        position = len(self.registers) - 1
        print(f" Saved to position {position}.")
        self._save_to_disk()
        self.print_all_registers()
        return position

    def _save_to_disk(self):
        with open(self.filename, 'w') as f:
            json.dump(self.registers, f, indent=4)

    def print_all_registers(self):
        print("\n--- CURRENT REGISTER LIST ---")
        for index, data in enumerate(self.registers):
            print(f"Position {index}: {data}")
        print("-----------------------------\n")

    def recall_register(self, position):
        if 0 <= position < len(self.registers):
            return self.registers[position]
        return f"Error: Position {position} is out of bounds."

cpu = PersistentCPU()
cpu.save_to_register("User_Alpha", 99, True)
cpu.save_to_register("User_Beta", 45, False, "Admin")
