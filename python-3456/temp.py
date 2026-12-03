# 3.17
import pandas as pd

# Read CSV file
data = pd.read_csv("data.csv", skipinitialspace=True)

# Print name and salary
for index, row in data.iterrows():
    print(row['Name'], "->", row['Salary'])



# 3.13
import pandas as pd

data = {
    'Department': ['IT', 'HR', 'IT', 'HR', 'Sales'],
    'Salary': [30000, 25000, 40000, 35000, 20000]
}

df = pd.DataFrame(data)

# Group data by Department
result = df.groupby('Department')['Salary'].mean()

print(result)

# 3.12
import pandas as pd

data = {
    'Marks': [60, 70, 80, 90, 100]
}

df = pd.DataFrame(data)

print(df.describe())



# 3.7 Read csv file 
file = open('PDS.csv' , 'r')

for line in file:
    data = line.strip().split(',')
    print(data[0] ,data[1]) 
    






# 6 . 1 > Function with return value 2 > default argumetn 
# 1 

def sum_avg(a , b):
    sum = a + b
    avg = sum / 2
    return sum , avg
    

s , a = sum_avg(18 , 12)

print(s , a)



# 5. Slicing Example 
# full_name = "Priyank Sharma"
# first_name = full_name[0:7]
# last_name =  full_name[8:]


# print(first_name)
# print(last_name)


# 4 . Range
# for i in range(0 , 10  , 2):
#     print(i)





# # 2. Fibonacci
# term = int(input("Enter The Term of Series : "))
# a = 0
# b = 1


# for i in range(term):
#     print(a)
#     next = a + b
#     a = b
#     b = next




