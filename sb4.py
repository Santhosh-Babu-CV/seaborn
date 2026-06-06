import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('fivethirtyeight')

tips=sns.load_dataset('tips')

sns.violinplot(tips['total_bill'])

sns.catplot(x='day',y='total_bill',kind='violin',hue='sex',data=tips)

sns.catplot(x='day',y='total_bill',kind='violin',hue='sex',split='True',data=tips)

plt.show()