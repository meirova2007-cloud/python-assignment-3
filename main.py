import os
import csv
import json

class FileManager:
    def __init__(self, filename):
        self.filename = filename
    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print(f"Error: {self.filename} not found.")
            return False
    def create_output_folder(self, folder="output"):
        print("Checking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []
    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
            print(f"Total students: {len(self.students)}")
            return self.students
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found. Please check the filename.")
        except Exception as e:
            print("Error loading file:", e)
    def preview(self, n=5):
        print("First 5 rows:")
        print("-" * 30)
        for s in self.students[:n]:
            print(
                f"{s['student_id']} | {s['age']} | {s['gender']} | "
                f"{s['country']} | GPA: {s['GPA']}"
            )
        print("-" * 30)

class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}
    def analyse(self):
        low_sleep_gpas = []
        high_sleep_gpas = []
        for s in self.students:
            try:
                sleep = float(s['sleep_hours'])
                gpa = float(s['GPA'])
                if sleep < 6:
                    low_sleep_gpas.append(gpa)
                else:
                    high_sleep_gpas.append(gpa)
            except ValueError:
                print(f"Warning: bad data for {s['student_id']}")
                continue
        low_avg = round(sum(low_sleep_gpas) / len(low_sleep_gpas), 2)
        high_avg = round(sum(high_sleep_gpas) / len(high_sleep_gpas), 2)
        self.result = {
            "analysis": "Sleep vs GPA",
            "total_students": len(self.students),
            "low_sleep": {
                "students": len(low_sleep_gpas),
                "avg_gpa": low_avg
            },
            "high_sleep": {
                "students": len(high_sleep_gpas),
                "avg_gpa": high_avg
            },
            "gpa_difference": round(high_avg - low_avg, 2)
        }
        return self.result

    def print_analysis(self):
        print("\n" + "-" * 30)
        print("Sleep vs GPA Analysis")
        print("-" * 30)
        print(f"Students sleeping < 6 hours : {self.result['low_sleep']['students']}")
        print(f"Average GPA (< 6 hours) : {self.result['low_sleep']['avg_gpa']}")
        print(f"Students sleeping >= 6 hours : {self.result['high_sleep']['students']}")
        print(f"Average GPA (>= 6 hours) : {self.result['high_sleep']['avg_gpa']}")
        print(f"Difference in avg GPA : {self.result['gpa_difference']}")
        print("-" * 30)

    def print_results(self):
        print("\n" + "=" * 30)
        print("ANALYSIS RESULT")
        print("=" * 30)
        print(f"Analysis : {self.result['analysis']}")
        print(f"Total students : {self.result['total_students']}")
        print("\n" + "-" * 30)
        print("Sleep < 6 hours:")
        print(f"Students : {self.result['low_sleep']['students']}")
        print(f"Average GPA : {self.result['low_sleep']['avg_gpa']}")
        print("Sleep >= 6 hours:")
        print(f"Students : {self.result['high_sleep']['students']}")
        print(f"Average GPA : {self.result['high_sleep']['avg_gpa']}")
        print("-" * 30)
        print(f"GPA difference : {self.result['gpa_difference']}")
        print("=" * 30)

class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path
    def save_json(self):
        try:
            with open(self.output_path, "w", encoding="utf-8") as f:
                json.dump(self.result, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print("Error saving file:", e)

def main():
    fm = FileManager("students.csv")
    if not fm.check_file():
        print("Stopping program.")
        return
    fm.create_output_folder()
    dl = DataLoader("students.csv")
    dl.load()
    dl.preview()
    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_analysis()
    analyser.print_results()
    saver = ResultSaver(analyser.result, "output/result.json")
    saver.save_json()
    print("\n" + "-" * 30)
    print("Lambda / Map / Filter")
    print("-" * 30)
    low_sleep = list(filter(lambda s: float(s['sleep_hours']) < 6, dl.students))
    print("Students with sleep < 6 hrs :", len(low_sleep))
    gpa_values = list(map(lambda s: float(s['GPA']), dl.students))
    print("GPA values (first 5) :", gpa_values[:5])
    stressed = list(filter(lambda s: float(s['mental_stress_level']) > 7, dl.students))
    print("Students with stress > 7 :", len(stressed))
    print("-" * 30)
    dl.load()
    dl_wrong = DataLoader("wrong_file.csv")
    dl_wrong.load()
if __name__ == "__main__":
    main()