import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('fivethirtyeight')

tips=sns.load_dataset('tips')

sns.jointplot(x='total_bill',y='tip',data=tips)

sns.jointplot(x='total_bill',y='tip',kind='hex',data=tips)

sns.jointplot(x='total_bill',y='tip',kind='kde',data=tips)

sns.jointplot(x='total_bill',y='tip',kind='reg',data=tips)

plt.show()