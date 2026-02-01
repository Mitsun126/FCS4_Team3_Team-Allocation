import matplotlib.pyplot as plt

# Initialize a list to hold the data
values = []

# Open the CSV file
with open('records.csv', 'r') as file:
    # Read the file line by line
    lines = file.readlines()

    for line in lines[1:]:  # Starting from index 1 to skip the header
        # Split the line by comma
        data = line.strip().split(',')
        
        # Convert the value from the GPA column to float and append to data
        values.append(float(data[5]))

# Create the histogram
plt.hist(values, bins=133, edgecolor='black')

# Add titles and labels
plt.title('Histogram of CGPA')
plt.xlabel('CGPA')
plt.ylabel('Frequency')

# Show the plot
plt.show()
