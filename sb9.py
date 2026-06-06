import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.style.use('fivethirtyeight')

iris=sns.load_dataset('iris')

sns.pairplot(iris)

sns.pairplot(iris,hue='species')

plt.show()