students_in_line = [
    {"name": "Marco", "minutes_left": 8, "items": 2, "teacher_pass": False},
    {"name": "Diane", "minutes_left": 15, "items": 1, "teacher_pass": False},
    {"name": "Kyle", "minutes_left": 5, "items": 6, "teacher_pass": False},
    {"name": "Ella", "minutes_left": 20, "items": 5, "teacher_pass": True},
]


def check_fast_lane(minutes_left, items, teacher_pass):
    # Teacher's pass always overrides
    if teacher_pass:
        return "Fast lane approved"
    elif minutes_left < 10 and items <= 3:
        return "Fast lane approved"
    else:
        return "Use regular line"


approved = 0

for student in students_in_line:
    result = check_fast_lane(
        student["minutes_left"],
        student["items"],
        student["teacher_pass"]
    )

    print(student["name"], "-", result)

    if result == "Fast lane approved":
        approved += 1
    else:
        print(f"You still have {student['minutes_left']} minutes left.")
        print("Please use the regular line.")

    print("-" * 30)

print("Total students approved for fast lane:", approved)

# Question 4
# Answer: Si Ella ay approved pa rin sa fast lane dahil may teacher's pass siya. Kahit 20 minutes pa ang natitira sa break niya at 5 ang items niya, ang teacher's pass ay override rule, kaya siya pa rin ang priority at makakagamit ng fast lane.

# Question 5
#Answer: Importante ang override rules sa rule-based systems dahil may mga special cases na mas priority kaysa sa normal rules. Sa program nato, ang teacher's pass ay override rule kaya dapat ito ang unang chinecheck. Kung time at number of items ang unang ichecheck, puwedeng ma-reject ang student kahit valid naman ang teacher's pass niya. Magiging mali ang magiging result ng program. Dahil dito, mahalagang ayusin ang order ng conditions para tama ang decision ng system. Nakakatulong din ang override rules para mas accurate at fair ang program. Sa ganitong paraan, nasusunod nang tama ang policies ng cafeteria.

# What if two rules conflict?
# Answer: Kung closed ang cafeteria for cleaning, dapat ito ang may pinakamataas na priority kahit may teacher's pass ang student. Kailangan magdagdag si Aliah ng bagong condition, tulad ng cafeteria_open, at ito ang unang ichecheck sa program. Kapag sarado ang cafeteria, automatic na hindi papayagan ang kahit sino na gumamit ng fast lane. Sa ganitong setup, ang cafeteria closed ang magiging highest priority rule kaysa sa teacher's pass.