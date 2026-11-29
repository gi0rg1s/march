# bgp-base
Keyword: BGP, Border Gateway Protocol, eBGP, iBGP, AS (Autonomous System), routing inter-AS, path vector, AS_PATH
Aggiornato: 2026-11-29

## Cosa è
BGP-4 è il protocollo che scambia le rotte tra sistemi autonomi (AS)
diversi: è quello che tiene insieme Internet. Dentro un AS si usano
protocolli interni (RIP, OSPF, EIGRP), tra AS si usa BGP.

## Concetti chiave
- Path vector: ogni rotta porta con sé l'elenco degli AS attraversati
  (AS_PATH). Serve anche a evitare i loop: se vedo il mio AS nel
  percorso, scarto la rotta.
- eBGP: vicini in AS diversi. iBGP: vicini nello stesso AS.
- I vicini (peering) si configurano a mano, su TCP porta 179.
- Non sceglie il percorso più veloce ma quello più adatto alle
  politiche; a parità, preferisce l'AS_PATH più corto.
- Messaggi: OPEN, UPDATE, KEEPALIVE, NOTIFICATION.
- Attributi principali: AS_PATH, NEXT_HOP, LOCAL_PREF, MED, ORIGIN.

## Comandi Cisco (esempio)
    router bgp 65001
     neighbor 10.0.0.2 remote-as 65002
     network 130.5.0.0 mask 255.255.192.0
Controlli: show ip bgp, show ip bgp summary, show ip route bgp.
Attenzione: il comando network annuncia la rete solo se esiste già
una rotta identica (stesso prefisso e maschera) nella tabella di
routing del router.


## Collegamenti
[[packet-tracer-3as]], [[distance-vector]], [[vlsm]]
