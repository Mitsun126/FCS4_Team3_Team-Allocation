import matplotlib.pyplot as plt

male_count = 0
female_count = 0

with open("records.csv", "r") as f:
    for line in f.readlines()[1:]:
        data = line.strip().split(',')
        if data[4] == "Female":
            female_count += 1
        else:
            male_count += 1

gender_count = [female_count, male_count]
gender_categories = ["Female", "Male"]

fig, ax = plt.subplots()

ax.bar(gender_categories, gender_count, width = 0.7)

plt.show()
        