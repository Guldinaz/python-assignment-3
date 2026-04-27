import os
import csv
import json
class FileManager:
    def __init__(self, filename):
        self.filename = filename
    def check_file(self):
        print('Checking file...')
        if os.path.exists(self.filename):
            base_name = os.path.basename(self.filename)
            print(f"File found: {base_name}")
            return True
        else:
            print(f"Error: {self.filename} not found.")
            return False

    def create_output_folder(self, folder='output'):
        print('\nChecking output folder...')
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
        print("\nLoading data...")
        try:
            with open(self.filename, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
            return []

    def preview(self, n=5):
        print(f"\nFirst {n} rows:")
        print("-" * 30)
        for student in self.students[:n]:
            sid = student.get('student_id')
            age = student.get('age')
            gender = student.get('gender')
            country = student.get('country')
            gpa = student.get('GPA')
            print(f"{sid} | {age} | {gender} | {country} | GPA: {gpa}")

class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        if not self.students:
            print("No data to analyse.")
            return {}
        sorted_students = sorted(
            self.students, 
            key=lambda x: float(x.get('final_exam_score', 0)), 
            reverse=True
        )
        top_10 = sorted_students[:10]
        top_scorers = list(filter(lambda s: float(s.get('final_exam_score', 0)) > 95, self.students))
        self.result = {
            "top_10_students": top_10,
            "total_top_scorers": len(top_scorers),
            "average_gpa": sum(float(s.get('GPA', 0)) for s in self.students) / len(self.students)
        }
        return self.result

    def print_results(self):
        print("\n--- Analysis Results ---")
        if not self.result:
            print("No results found. Run analyse() first.")
            return
        print(f"Students with exam score > 95: {self.result['total_top_scorers']}")
        print(f"Average GPA of all students: {self.result['average_gpa']:.2f}")
        print("\nTop 10 Students by Exam Score:")
        print("-" * 30)
        for i, student in enumerate(self.result['top_10_students'], 1):
            sid = student.get('student_id')
            score = student.get('final_exam_score')
            print(f"{i}. {sid} | Score: {score}")
        print("-" * 30)

if __name__ == "__main__":
    target_file = r"C:\Users\guldi\OneDrive\Рабочий стол\асик пу\students.csv"
    fm = FileManager(target_file)
    if fm.check_file():
        fm.create_output_folder()
        dl = DataLoader(target_file)
        student_data = dl.load()
        if student_data:
            dl.preview(5)
            analyser = DataAnalyser(student_data)
            analyser.analyse()
            analyser.print_results()

class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(self.result, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print(f"Error writing to file: {e}")

if __name__ == "__main__":
    FILE_PATH = r"C:\Users\guldi\OneDrive\Рабочий стол\асик пу\students.csv"
    fm = FileManager(FILE_PATH)
    if not fm.check_file():
        print('Stopping program.')
        sys.exit() 
    fm.create_output_folder()
    dl = DataLoader(FILE_PATH)
    dl.load()
    dl.preview()
    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()
    saver = ResultSaver(analyser.result, 'output/result.json')
    saver.save_json()
