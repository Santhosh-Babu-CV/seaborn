import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('fivethirtyeight')

titanic=sns.load_dataset('titanic')

titanic['age'].fillna(titanic['age'].mean(),inplace=True)

#sns.distplot(titanic['age'])

#sns.distplot(titanic['age'],bins=100,kde=False)

#sns.distplot(titanic['age'],hist=False)

#sns.distplot(titanic['age'],hist=False,kde=False,rug=True)

sns.distplot(titanic[titanic['survived']==1]['age'])
sns.distplot(titanic[titanic['survived']==0]['age'])

plt.show()