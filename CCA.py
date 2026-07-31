import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv("data_science_job.csv")
# print(data.head(5))

# print(data.isnull().mean()*100)

cols=[var for var in data.columns
      if data[var].isnull().mean()<0.05 
      and  data[var].isnull().mean()>0]

# print(data[cols].sample(5))

new_data = data[cols].dropna()
print(data.shape)
print(new_data.shape)

# new_data.hist()
# plt.show()

fig, axes=plt.subplots()
axes.hist(data['training_hours'],bins=40,color='red')
axes.hist(new_data['training_hours'],bins=40,color='green')

fig,axes=plt.subplots()
axes.hist(data['city_development_index'],bins=40,color='red')
axes.hist(new_data['city_development_index'],bins=40,color='green')


temp = pd.concat([
            # percentage of observations per category, original data
            data['enrolled_university'].value_counts() / len(data),

            # percentage of observations per category, cca data
            new_data['enrolled_university'].value_counts() / len(new_data)
        ],
        axis=1
        )

# add column names
temp.columns = ['original', 'cca']
print(temp)