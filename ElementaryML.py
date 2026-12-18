from matplotlib import pyplot as plt
import pandas as pd
import numpy as np

# Load dataset
url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/iris.csv"
names = ['sepal-length', 'sepal-width', 'petal-length', 'petal-width', 'class']
dataset = pd.read_csv(url, names=names)

print(dataset.shape)

fig, (ax, ac) = plt.subplots(2, 1 ,figsize=(10, 6))
ax.scatter(dataset['sepal-length'], dataset['sepal-width'], c='blue', label='Sepal')
ac.scatter(dataset['petal-length'], dataset['petal-width'], c='red', label='Petal')
ax.set_xlabel('Sepal Length')
ax.set_ylabel('Sepal Width')
ax.set_title('Iris Dataset: Sepal Dimensions')
ax.legend()
ac.set_xlabel('Petal Length')
ac.set_ylabel('Petal Width')
ac.set_title('Iris Dataset: Petal Dimensions')
ac.legend()
plt.tight_layout()
plt.show()