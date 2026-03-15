import matplotlib.pyplot as plt
import numpy as np
randomNum = np.random.randint(1,10,500)
print(f"array random:{randomNum}") #Array di numeri random interi
freq = np.unique(randomNum, return_counts=True)
print(freq)

#Istogramma normalizzato
plt.hist(randomNum, bins=5, density=True, color='blue', alpha=0.7)
plt.xlabel('Valori')
plt.ylabel('Frequenza assoluta')
plt.title('Istogramma normalizzato')
plt.show()

#Istogramma non normalizzato
plt.hist(randomNum, bins=18, density=False, color='blue', alpha=0.7)
plt.xlabel('Valori')
plt.ylabel('Frequenza assoluta')
plt.title('Istogramma non normalizzato')
plt.show()