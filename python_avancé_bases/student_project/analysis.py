import statistics
from pathlib import Path


def analyze_students(students):
    averages = [student["average"] for student in students]
    ages = [student["age"] for student in students]

    return {
        "mean": statistics.mean(averages),
        "median": statistics.median(averages),
        "standard_deviation": statistics.pstdev(averages),
        "minimum_average": min(averages),
        "maximum_average": max(averages),
        "mean_age": statistics.mean(ages)
    }


def save_report(results, filename="results/report.txt"):
    output_path = Path(filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        file.write("STUDENT CLASS ANALYSIS\n")
        file.write("======================\n\n")
        file.write(f"Mean: {results['mean']:.2f}\n")
        file.write(f"Median: {results['median']:.2f}\n")
        file.write(
            f"Standard deviation: "
            f"{results['standard_deviation']:.2f}\n"
        )
        file.write(
            f"Minimum average: {results['minimum_average']:.2f}\n"
        )
        file.write(
            f"Maximum average: {results['maximum_average']:.2f}\n"
        )
        file.write(f"Mean age: {results['mean_age']:.2f}\n")