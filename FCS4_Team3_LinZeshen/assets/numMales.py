import matplotlib.pyplot as plt

# Initialize a list to hold the data
values = []
count = 0
num_male = 0

# Open the CSV file
with open('records.csv', 'r') as file:
    # Read the file line by line
    lines = file.readlines()

    for line in lines[1:]:  # Starting from index 1 to skip the header
        count += 1
        # Split the line by comma
        data = line.strip().split(',')
        gender = data[4]
        if gender == 'Male':
            num_male += 1
        
        if count == 50:
            values.append(num_male)
            count = 0
            num_male = 0

# Create the histogram
plt.hist(values, bins=30, rwidth=1, color='skyblue', edgecolor='black', align='mid')

# Add titles and labels
plt.title('Distribution of Males across Tutorial Group')
plt.xlabel('Number of Males')
plt.ylabel('Frequency')

# Show the plot
plt.show()