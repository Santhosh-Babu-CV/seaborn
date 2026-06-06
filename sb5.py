import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('fivethirtyeight')

tips=sns.load_dataset('tips')

sns.catplot(x='smoker',y='total_bill',hue='sex',kind='bar',data=tips)

sns.catplot(x='smoker',y='total_bill',hue='sex',estimator=np.median,kind='bar',data=tips)

sns.catplot(x='smoker',y='total_bill',hue='sex',estimator=np.var,kind='bar',data=tips)

sns.catplot(x='smoker',y='total_bill',hue='sex',estimator=np.std,kind='bar',data=tips)

sns.catplot(x='sex',hue='smoker',kind='count',data=tips)

plt.show()