# router-simulator-ip
Keyword: simulatore di router, router simulator, instradamento, routing, tabella di routing, Longest Prefix Match, PHP, MySQL
Aggiornato: 2026-11-29

## Cosa è
Simulatore di router reale con la sua tabella di instradamento.
Si possono aggiungere altri router e verificare il funzionamento
del routing tra più dispositivi. Progetto scolastico (TDI).

## Stack
- Frontend: HTML, JavaScript e CSS
- Backend: PHP, con architettura a oggetti (OOP)
- Database: MySQL, 3 tabelle (routers, routes, interfaces)
- Logica di instradamento: Longest Prefix Match (vedi [[longest-prefix-match]])
- PWA configurata
- Hosting: CloudPanel (vedi [[deploy-cloudpanel]])

## Decisioni prese (e perché)
- Backend a oggetti (OOP): (da completare: perché? come sono divise le classi?)
- Longest Prefix Match per scegliere la route: (da completare: perché
  funziona come nei router reali? come lo hai implementato?)
- Tre tabelle separate (routers, routes, interfaces): (da completare:
  cosa contiene ciascuna e come sono collegate?)
- PHP + MySQL invece di una soluzione solo lato client: (da completare)

## Problemi e soluzioni
(da completare: un problema vero che hai risolto, per esempio un
bug nella scelta della route, nel confronto dei prefissi o nel deploy,
e come lo hai risolto)

## Collegamenti
[[longest-prefix-match]], [[vlsm]], [[distance-vector]], [[deploy-cloudpanel]]