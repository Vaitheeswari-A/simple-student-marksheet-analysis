import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('marksheet.csv')
print("Size of the data set is: ", df.size)
print("The list of column we have are", list(df.columns))

#checking for missing data
missing_value = df.isnull().sum()
if missing_value.sum() != 0:
    print(missing_value)
else:
    print("No missing value.")

#calculation:
df['total_score'] = df['Science'] + df['English'] + df['History'] + df['Maths']
df['avg_score'] = df[['Science', 'English', 'History', 'Maths']].mean(axis = 1)
print("The Average score is: \n", df['avg_score'])

df['Results'] = np.where(df['avg_score']< 40, 'Failed', 'Passed')
print (df[['Name', 'id', 'Results']])

#Grading system
conditions =[
    df['avg_score'] >= 95,
    df['avg_score'] >= 90,
    df['avg_score'] >= 75,
    df['avg_score'] >= 60,
    df['avg_score'] >= 50,
    df['avg_score'] >= 40,
]

choices = ['S', 'A+', 'B', 'C', 'D', 'D-']

df['Grade'] = np.select(conditions, choices, default= 'F')
score = df[['Name', 'Grade']]
print(score)

#sorting
sort_value = df.sort_values(by = 'avg_score', ascending= False)
print(sort_value)

grade = df['Grade'].value_counts()
print(grade)

#visual
df['avg_score'].hist(bins = 10)
plt.show()