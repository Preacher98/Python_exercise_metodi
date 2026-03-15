import numpy as np
import matplotlib.pyplot as plt

frequenza = [2,20,59,89,62,15,14,21,48,72,61,28,9]
numlettere = [3,4,5,6,7,8,9,10,11,12,13,14,15]
plt.bar( numlettere, frequenza, width=1.0, edgecolor='black', align='center') #bar si usa per dati non grezzi! 
plt.xlabel('Frequenza')
plt.ylabel('Num-lettere')
plt.xticks(numlettere) #permette di forzare la visualizzazione di tutti i valori in asse x

plt.tight_layout() #permtte di adattare la dimensione del grafico in automatico
plt.show()

#calcolo media e moda
freq = np.array(frequenza)
numL = np.array(numlettere)
N = 500

media = np.sum(numL * freq)/N
print("media=",media)
print("moda=",max(freq))

#momento empirico di ordine 2,3,4
mom_emp_2 = np.sum(((numL-media)**2)*freq)/N 
print("Mom2=",mom_emp_2)
mom_emp_3 = np.sum(((numL-media)**3)*freq)/N 
print("Mom3=",mom_emp_3)
mom_emp_4 = np.sum(((numL-media)**4)*freq)/N 
print("Mom4=",mom_emp_4)

#skewness e curtosi
skewness = mom_emp_3 / (mom_emp_2)**1.5 #Il valore vicino allo 0 ci dice che la distribuzione è tutto sommato simmetrica al netto di una leggera coda verso destra 
print("skewn =", skewness)
curtosi = mom_emp_4 / (mom_emp_2)**2 
scarto_curt = curtosi - 3 #essendo negativo lo scarto ci dice, come vediamo nel grafico, che i valori non si concentrano attorno ad un dato ma su due dati creando una struttura bimodale
print("curtosi=",curtosi,"scarto curtosi=",scarto_curt)