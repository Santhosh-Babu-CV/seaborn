import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('fivethirtyeight')

tips=sns.load_dataset('tips')

sns.boxplot(tips['total_bill'])

sns.catplot(x='day',y='total_bill',kind='box',data=tips)

sns.catplot(x='day',y='total_bill',hue='sex',kind='box',data=tips)

plt.show()