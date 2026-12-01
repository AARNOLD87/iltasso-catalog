# Catalogo IlTasso

Il catalogo dei prodotti che l'app [IlTasso](https://github.com/AARNOLD87/iltasso) scarica
all'apertura: BTP retail, Buoni fruttiferi postali, offerte Supersmart.

L'app legge `catalogo.json` da

```
https://raw.githubusercontent.com/AARNOLD87/iltasso-catalog/main/catalogo.json
```

e lo usa al posto della copia che ha dentro, se è valido. Se manca la rete o il file non
supera i controlli, l'app resta sull'ultima copia buona.

## Regole

- **Ogni tasso ha la sua fonte.** Ogni prodotto elenca in `sources` i documenti ufficiali
  dell'emittente da cui vengono le cifre. Mai un tasso senza fonte.
- **Un prodotto non si toglie mai.** Chi lo possiede lo ritroverebbe nascosto nell'app.
  Un prodotto chiuso resta, con le sue date.
- **Un `id` non cambia mai**: è ciò che lega un prodotto a chi lo possiede.
- **`version` cambia solo se cambia il formato.** Un'app che non conosce la versione
  ignora il file e resta sulla sua copia.
- Le modifiche arrivano da pull request: anche quelle proposte da BtpAgent si leggono
  prima del merge.
