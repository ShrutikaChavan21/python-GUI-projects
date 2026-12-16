import tkinter as tk
from tkinter import messagebox
import json
import os

class Patient:
    def __init__(self, p_id, name, age, gender, visits):
        self.p_id = p_id
        self.name = name
        self.age = age
        self.gender = gender
        self.visits = visits

class HospitalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Patient System")
        self.root.geometry("400x480")
        self.file_name = "patients.json"
        self.patients = {}

        self.load_data()
        self.build_ui()

    def build_ui(self):
        tk.Label(self.root, text="Hospital Patient Record", font=("Arial", 14, "bold")).pack(pady=10)

        # Form fields
        self.entries = {}
        fields = ["Patient ID", "Name", "Age", "Gender", "Visit History"]
        for field in fields:
            frame = tk.Frame(self.root)
            frame.pack(fill="x", padx=20, pady=3)
            tk.Label(frame, text=f"{field}:", width=12, anchor="w").pack(side="left")
            entry = tk.Entry(frame)
            entry.pack(side="right", expand=True, fill="x")
            self.entries[field] = entry

        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Add / Update", command=self.save_patient, width=12).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Search ID", command=self.search_patient, width=12).pack(side="left", padx=5)

        # Display area
        self.display = tk.Text(self.root, height=10, width=45)
        self.display.pack(pady=5)

    def save_patient(self):
        p_id = self.entries["Patient ID"].get().strip()
        name = self.entries["Name"].get().strip()
        age_input = self.entries["Age"].get().strip()
        gender = self.entries["Gender"].get().strip()
        visit = self.entries["Visit History"].get().strip()

        # Exception handling & Input validation
        if not p_id or not name or not age_input:
            messagebox.showerror("Error", "ID, Name, and Age are required!")
            return

        try:
            age = int(age_input)
            if age <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Age must be a positive integer!")
            return

        # Dictionaries & OOP update logic
        if p_id in self.patients:
            p = self.patients[p_id]
            p.name, p.age, p.gender = name, age, gender
            if visit:
                p.visits.append(visit)
        else:
            visits = [visit] if visit else []
            self.patients[p_id] = Patient(p_id, name, age, gender, visits)

        self.save_file()
        messagebox.showinfo("Success", "Record saved successfully!")
        self.clear_fields()

    def search_patient(self):
        p_id = self.entries["Patient ID"].get().strip()
        self.display.delete("1.0", tk.END)

        if p_id in self.patients:
            p = self.patients[p_id]
            history = "\n".join([f"- {v}" for v in p.visits]) if p.visits else "No visit history."
            info = f"ID: {p.p_id}\nName: {p.name}\nAge: {p.age}\nGender: {p.gender}\n\nVisits:\n{history}"
            self.display.insert(tk.END, info)
        else:
            messagebox.showwarning("Not Found", "No record found for this ID.")

    def save_file(self):
        # File handling
        data = {k: v.__dict__ for k, v in self.patients.items()}
        with open(self.file_name, "w") as f:
            json.dump(data, f)

    def load_data(self):
        # File handling with error check
        if os.path.exists(self.file_name):
            try:
                with open(self.file_name, "r") as f:
                    data = json.load(f)
                    for k, v in data.items():
                        self.patients[k] = Patient(v["p_id"], v["name"], v["age"], v["gender"], v["visits"])
            except Exception:
                pass

    def clear_fields(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalApp(root)
    root.mainloop()
