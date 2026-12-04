import pandas as pd

# Read the number of student records
n = int(input("Enter number of students: "))

# Read n student records
records = []
for _ in range(n):
    name, marks, attendance = input().split()
    records.append({
        "Name": name,
        "Marks": float(marks),
        "Attendance": float(attendance)
    })

# Store records in a Pandas DataFrame
df = pd.DataFrame(records)

# Filter eligible students (marks >= 60 and attendance >= 75)
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

# Sort by Marks descending, then Name ascending (alphabetically) for ties
eligible_sorted = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

# Display results
if eligible_sorted.empty:
    print("No Eligible Students")
else:
    print("Eligible Records:")
    print(eligible_sorted.to_string(index=False))
    print(f"Total Eligible Count: {len(eligible_sorted)}")
