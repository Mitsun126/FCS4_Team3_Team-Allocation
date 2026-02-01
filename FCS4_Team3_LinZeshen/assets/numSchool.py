import matplotlib.pyplot as plt

# Initialize a list to hold the data
schools = []

# Open the CSV file
with open('records.csv', 'r') as file:
    # Read the file line by line
    lines = file.readlines()

    for line in lines[1:]:  # Starting from index 1 to skip the header
        # Split the line by comma
        data = line.strip().split(',')
        
        if data[2] not in schools:
            schools.append(data[2])

sch_count = [0 for i in range(len(schools))]

# Open the CSV file
with open('records.csv', 'r') as file:
    # Read the file line by line
    lines = file.readlines()

    for line in lines[1:]:  # Starting from index 1 to skip the header
        # Split the line by comma
        data = line.strip().split(',')
        
        sch_index = schools.index(data[2])
        sch_count[sch_index] += 1



fig, ax = plt.subplots()

ax.bar(schools, sch_count, width = 0.7)

plt.show()

# Show the plot
plt.show()
