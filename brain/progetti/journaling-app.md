# journaling-app
Keyword: journaling app, taccuini, Zinnia, Vue.js, Fabric.js, canvas, PHP, PWA, CloudPanel, sessioni PHP, JSON, Flutter
Aggiornato: 2026-11-29

## Cosa è
Web app di journaling ispirata a Zinnia: taccuini con pagine
personalizzabili, con sticker e washi tape creati con Linea Sketch.
Obiettivo: portarla alla maturità, in una versione scalabile
su Apple e Android.

## Stack
- Frontend: Vue.js + Fabric.js (canvas)
- Backend: PHP con autenticazione a sessioni
- Database: 3 tabelle (users, taccuini, pagine)
- Stato del canvas salvato come JSON; comunicazione client/server
  tramite DB + JSON
- PWA configurata
- Hosting: CloudPanel (vedi [[deploy-cloudpanel]])

## Decisioni prese (e perché)
- JSON per lo stato del canvas: (da completare: perché?)
- Sessioni PHP invece di token: (da completare: perché?)
- Tre sole tabelle: (da completare: cosa contiene "pagine"?)
- PWA come primo passo verso mobile: (da completare)

## Decisione aperta
Flutter (consigliato) oppure restare sullo stack attuale per Apple
e Android. (da completare: pro e contro che hai trovato)

## Problemi e soluzioni
(da completare: un problema reale che hai risolto, per esempio
salvataggio del canvas, sessioni, PWA o deploy, e come)

## Collegamenti
[[deploy-cloudpanel]], [[canvas-json-fabric]], [[auth-sessioni-php]]
