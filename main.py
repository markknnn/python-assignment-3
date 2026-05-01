import os
import csv
import json

# ===== Task 1 — FileManager =====
class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print("File found:", self.filename)
            return True
        else:
            print("Error:", self.filename, "not found.")
            return False

    def create_output_folder(self, folder='output'):
        print("Checking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print("Output folder created:", folder + "/")
        else:
            print("Output folder already exists:", folder + "/")


# ===== Task 2 — DataLoader =====
class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    self.students.append(row)

            print("Data loaded successfully:", len(self.students), "students")
            return self.students

        except FileNotFoundError:
            print("Error: file not found.")
            return []

    def preview(self, n=5):
        print("First", n, "rows:")
        print("-" * 30)

        for i in range(n):
            s = self.students[i]
            print(
                s["student_id"], "|",
                s["age"], "|",
                s["gender"], "|",
                s["country"], "|",
                "GPA:", s["GPA"]
            )

        print("-" * 30)


# ===== Task 3 — DataAnalyser =====
class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        country_counts = {}

        for s in self.students:
            country = s["country"]

            if country in country_counts:
                country_counts[country] += 1
            else:
                country_counts[country] = 1

        total_countries = len(country_counts)
        top_3 = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)[:3]

        self.result = {
            "total_countries": total_countries,
            "top_3": top_3,
            "all_countries": country_counts
        }

        return self.result

    def print_results(self):
        print("-" * 30)
        print("Country Analysis")
        print("-" * 30)

        print("Total countries :", self.result["total_countries"])
        print("Top 3 Countries:")

        for i in range(len(self.result["top_3"])):
            country, count = self.result["top_3"][i]
            print(i + 1, ".", country, ":", count)

        print("-" * 30)


# ===== Task 4 — ResultSaver =====
class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, "w", encoding="utf-8") as f:
                json.dump(self.result, f, indent=4)

            print("Result saved to", self.output_path)

        except Exception as e:
            print("Error saving file:", e)


# ===== Task 5 — Main =====
fm = FileManager('students.csv')

if not fm.check_file():
    print("Stopping program.")
    exit()

fm.create_output_folder()

dl = DataLoader('students.csv')
dl.load()
dl.preview()

analyser = DataAnalyser(dl.students)
analyser.analyse()
analyser.print_results()

saver = ResultSaver(analyser.result, 'output/result.json')
saver.save_json()