from pyscript import display, document

def calculate_gwa(e):
    first = document.getElementById("first_name").value.strip().title()
    last = document.getElementById("last_name").value.strip().title()
    if not first or not last:
        display("Please enter your name.", target="output")
        return

    try:
        science = float(document.getElementById("science").value)
        math = float(document.getElementById("math").value)
        english = float(document.getElementById("english").value)
        filipino = float(document.getElementById("filipino").value)
        ict = float(document.getElementById("ict").value)
        pe = float(document.getElementById("pe").value)
    except:
        display("All grades must be numbers.", target="output")
        return

    units = {"Science": 3, "Math": 3, "English": 2, "Filipino": 2, "ICT": 2, "PE": 1}
    grades = {"Science": science, "Math": math, "English": english, "Filipino": filipino, "ICT": ict, "PE": pe}
    total_units = sum(units.values())
    weighted_sum = sum(grades[subj] * units[subj] for subj in grades)
    gwa = weighted_sum / total_units

    remark = "PASSED 🎉" if gwa >= 75 else "FAILED ❌"

    summary = "\n".join([f"{subj}: {grades[subj]:.0f}" for subj in grades])
    display(f"Name: {first} {last}", target="student_info")
    display(summary, target="summary")
    display(f"Your GWA is {gwa:.2f} — {remark}", target="output")
