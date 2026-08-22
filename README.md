# Paraveda — Command Center CRM

## Qu'est-ce que c'est ?

Ce projet transforme l'interface du CRM existant (`CRM.html`) en un **Command Center** moderne, professionnel et responsive, **sans modifier ni supprimer quoi que ce soit** du CRM original.

- ✅ Toutes les données restent intactes (commandes, clients, produits, villes, employées, commissions, remarques, historique, etc.)
- ✅ Toutes les pages existantes restent accessibles (Commandes, Dashboard, Les renvois, Produits, Objectifs, Suivi confirmation, Pièce, Réclamations, Statistiques, Suivi rentabilité, Sheet 129, Villes, Work Times, Work Team, Ranking, Live Activity, Heatmap, CRM Ads, Salaire, Users, Historique, pages des employées et pages personnalisées)
- ✅ Toutes les fonctions existantes restent utilisables
- ✅ Aucune règle de calcul n'a été changée (commissions, salaires, CA, livraisons, etc.)
- ✅ Le fichier original `CRM.html` n'a pas été touché

## Comment lancer ?

Utilisez un petit serveur HTTP (nécessaire pour que le Command Center puisse lire les mêmes données que le CRM via `localStorage`).

```bash
cd dsvsv
python3 -m http.server 8000 --bind 0.0.0.0
```

Puis ouvrez : **http://localhost:8000**

`index.html` est le point d'entrée. Il affiche le Command Center et charge `CRM.html` intact dans un cadre ; cliquez sur une page de la barre latérale pour ouvrir la page correspondante du CRM d'origine.

## Fichiers

| Fichier | Rôle |
|---|---|
| `index.html` | Nouveau **Command Center** (UI/UX upgrade) |
| `CRM.html` | CRM original — **conservé tel quel** (aucune modification) |

## Sections du Command Center

- 👋 Accueil avec sélecteur de période (Aujourd'hui / Hier / Cette semaine / Ce mois / Personnalisé)
- 📊 Cartes KPI : commandes, confirmations, confirmées, expédiées, livrées, retours, annulées, CA, bénéfice net, taux de confirmation
- 🛠️ Pipeline des commandes interactif (Nouveau → Confirmation → Confirmé → Expédié → Livré → Retour / Annulé)
- 🚨 Alertes intelligentes et 🤖 Recommandations
- 👩‍💼 Performance de l'équipe (rankings, taux, commissions, score)
- 📈 Revenus & Bénéfices (graphique CA vs profit)
- 🎯 Objectifs du jour
- 📞 Clients à rappeler
- 🏙️ Analyse par ville et 📦 Analyse produits
- 📊 Analytics (confirmation rate, delivery rate, return rate, cancellation rate, AOV, revenue, profit…)
- 🔥 Live Activity et 🔔 Notifications
- 🔍 Recherche globale (client, téléphone, commande, produit, ville, employée)
- ⚡ Quick Actions → redirigent vers les fonctions **existantes** du CRM

## Principe de non-régression

Le Command Center ne fait que **lire** les mêmes clés `localStorage` que le CRM existant. Toute action qui modifie des données (ajouter une commande, confirmer, ajouter une remarque, changer un statut, etc.) ouvre le CRM original et utilise ses propres fonctions. Rien n'est dupliqué ni remplacé.
