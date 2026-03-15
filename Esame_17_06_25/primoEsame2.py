import matplotlib.pyplot as plt
import numpy as np
#quesito 1
#Il lancio di un dado segue una distribuzione discrete uniforme, in quando tutti i risultati hanno la stessa probabilità di poter uscire. Un dado ha 6 facce quindi i numeri da 1 a 6 hanno la probabilità di 1/6 di poter uscire, quindi si dice equiprobabile.

#quesito 2
#simulare il gioco dell'oca ed effetturare un numero di lanci tali cui somma non superi il numero 100.
lanci = []
n_partite =100
mosse_partite = []

for _ in range(n_partite):
    n_lanci = 0
    somma_caselle = 0
    while somma_caselle <= 100:
        lancio = np.random.randint(1,7)
        if somma_caselle + lancio <= 100:
            somma_caselle += lancio
            lanci.append(lancio)
            n_lanci += 1
        else:
            mosse_partite.append(n_lanci)
            break

facce_Dado, frequenze = np.unique(lanci, return_counts=True)
print(f"lanci effettuati:{lanci}")
print(f"lanci effettuati per partita: {mosse_partite}, {np.mean(mosse_partite)}")
print("numero di lanci =",n_lanci)
print(np.sum(lanci))
print(f"Dado={facce_Dado} frequenze={frequenze}")
#plottiamo i risultati
plt.hist(lanci, bins=range(1,8), align='left', density=True, color='blue', alpha=0.7, edgecolor='black')
plt.title('Frequenza d uscita dei numeri di un dado') #titolo del grafico
plt.xlabel('Facce del dado') #etichetta x
plt.ylabel('Frequenza di uscita') #etichetta y
plt.xticks(range(1,7)) #range per forzare a visualizzare le facce del dado
plt.tight_layout() #sistema in automatico le dimensioni 
plt.show()

#calcolo delle statistiche quesito 3
indice_max = np.argmax(frequenze)
indice_min = np.argmin(frequenze)
media = np.mean(frequenze)
print("Il numero più uscito è il",facce_Dado[indice_max], "il numero meno uscito è", facce_Dado[indice_min],"la media è",media)

