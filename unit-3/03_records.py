with open("students.csv", "w") as f:
    f.write("R25EV001,Ananya,86\nR25EV017,Bhuvan,90\nR25EV003,Chaitanya,78\n")
with open("students.csv") as f:
    lines=f.readlines()
with open("students.csv", "w") as f:
    for line in lines:
        if line.startswith("R25EV017"):
            line="R25EV017,Bhuvan,95\n"
        f.write(line)
print(open("students.csv").read(),end="")
