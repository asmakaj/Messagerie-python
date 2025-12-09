# 💬 DMify — Messagerie Interne en Python

![Python](https://img.shields.io/badge/Python-3.6+-blue?logo=python)
![POO](https://img.shields.io/badge/Paradigme-POO-orange)
![Status](https://img.shields.io/badge/Status-Fonctionnel-brightgreen)
![License](https://img.shields.io/badge/License-MIT-green)

---

```
                                    ██████╗  ███╗   ███╗ ██╗ ███████╗ ██╗   ██╗
                                    ██╔══██╗ ████╗ ████║ ██║ ██╔════╝ ██║   ██║
                                    ██║  ██║ ██╔████╔██║ ██║ █████╗   ██║   ██║
                                    ██║  ██║ ██║╚██╔╝██║ ██║ ██╔══╝   ██║   ██║
                                    ██████╔╝ ██║ ╚═╝ ██║ ██║ ██║      ╚██████╔╝
                                    ╚═════╝  ╚═╝     ╚═╝ ╚═╝ ╚═╝       ╚═════╝
                                              Messagerie Simple & Efficace
```

---

## ✨ Présentation

Ce projet implémente un **système de messagerie interne** permettant à des utilisateurs d'échanger des messages en simulant une communication privée, comme dans un service de discussion interne.

L'objectif principal est de **mettre en pratique la Programmation Orientée Objet (POO)** en Python :  
✔️ Création et manipulation de classes  
✔️ Gestion des listes d'objets  
✔️ Encapsulation des comportements  
✔️ Gestion de la persistance (JSON)  
✔️ Interface utilisateur en terminal  
✔️ Validation des données

---

## 🚀 Installation & Lancement

### Prérequis
- Python 3.6 ou supérieur
- Aucune dépendance externe (bibliothèque standard uniquement)

### Démarrage rapide

```bash
# Créer la démo avec des utilisateurs et messages de test
python messagerie_finale2.0.py --demo

# Lancer l'application
python messagerie_finale2.0.py
```

### Comptes de démonstration

Après avoir lancé la démo, connectez-vous avec :

| Utilisateur | Mot de passe | Messages reçus |
|------------|--------------|----------------|
| Asma       | asma123      | 2 messages     |
| Hafsa      | hafsa123     | 2 messages     |
| Alaa       | alaa123      | 2 messages     |

---

## 🧱 Architecture du Projet

```
messagerie-finale/
│
├── messagerie_finale2.0.py   # Application complète (tout-en-un)
├── donnees.json              # Stockage persistant (généré automatiquement)
└── README.md                 # Documentation
```

### Structure interne du code

```python
# Classes principales
├── Utilisateur    # Gestion des comptes utilisateurs
├── Message        # Structure d'un message
│
# Fonctions de gestion
├── charger_donnees()        # Lecture JSON
├── sauvegarder_donnees()    # Écriture JSON
├── creer_compte()           # Création utilisateur
├── se_connecter()           # Authentification
├── envoyer_message()        # Envoi de messages
├── lire_messages()          # Lecture et gestion
├── voir_historique()        # Consultation historique
└── creer_demo()             # Génération de données test
```

---

## 👤 Classe Utilisateur

Chaque utilisateur possède :

| Attribut | Type | Description |
|----------|------|-------------|
| `nom` | `str` | Nom d'utilisateur unique |
| `mot_de_passe` | `str` | Mot de passe (en clair pour ce projet éducatif) |
| `messages` | `list[Message]` | Liste des messages reçus |

### Méthodes disponibles
- Accès à la boîte de réception
- Gestion des messages reçus
- Association automatique messages ↔ utilisateur

---

## ✉️ Classe Message

Un message contient :

| Attribut | Type | Description |
|----------|------|-------------|
| `expediteur` | `str` | Qui a envoyé le message |
| `destinataire` | `str` | À qui il est destiné |
| `texte` | `str` | Le contenu du message |
| `date` | `str` | Horodatage automatique (format: JJ/MM/AAAA HH:MM) |
| `lu` | `bool` | Statut de lecture (False par défaut) |

### Fonctionnalités
- Création automatique de l'horodatage
- Statut lu/non lu modifiable
- Sérialisation JSON pour la sauvegarde

---

## 📨 Fonctionnalités du Système

### 🔐 Authentification
- Création de compte avec validation
- Connexion sécurisée (mot de passe caché via `getpass`)
- Gestion de session

### ✉️ Messagerie
- Envoi de messages multi-lignes
- Support des emojis
- Vérification de l'existence du destinataire
- Sauvegarde automatique

### 📬 Boîte de réception
- Affichage des messages avec statut (● non lu / ✓ lu)
- Marquage comme lu
- Suppression de messages
- Interface intuitive avec emojis

### 📜 Historique
- Consultation de tous les échanges
- Filtrage par utilisateur
- Affichage avec direction des messages (→ envoyé / ← reçu)

### 💾 Persistance
- Sauvegarde automatique en JSON
- Chargement au démarrage
- Encodage UTF-8 (support complet des caractères)

---

## 💻 Exemple d'utilisation

### Scénario complet

```bash
# 1. Créer la démo
$ python messagerie_finale2.0.py --demo
🎬 Création de la démo...
✅ Démo créée !

# 2. Lancer l'application
$ python messagerie_finale2.0.py

# 3. Se connecter
📨 SYSTÈME DE MESSAGERIE
==================================================
1. 🆕 Créer un compte
2. 🔐 Se connecter
3. 🚪 Quitter
==================================================
Votre choix : 2

🔐 === CONNEXION ===
Nom d'utilisateur : Hafsa
Mot de passe : ******
✅ Bienvenue Hafsa !

# 4. Lire les messages
📨 Menu de Hafsa
==================================================
1. ✉️  Envoyer un message
2. 📬 Lire mes messages
3. 📜 Voir l'historique
4. 🚪 Se déconnecter
==================================================
Votre choix : 2

📬 === MES MESSAGES ===

[1] ● De: Asma | 📅 09/12/2025 15:30
    💬 Hey ! Regarde ça marche ! 🎉

[2] ● De: Alaa | 📅 09/12/2025 15:31
    💬 Tu as vu le projet ? C'est génial !

⚡ Actions : [numéro] m (marquer lu) | [numéro] s (supprimer)
Votre choix : 1 m
✅ Message marqué comme lu.

# 5. Envoyer une réponse
Menu : 1

✉️  === ENVOYER UN MESSAGE ===

👥 Utilisateurs disponibles :
  • Asma
  • Alaa

Destinataire : Asma

💬 Écrivez votre message (ligne vide pour terminer) :
Merci Asma ! Ça fonctionne parfaitement 😊

✅ Message envoyé à Asma !
```

---

## 🎨 Interface avec Emojis

Le système utilise des emojis pour rendre l'interface plus claire et agréable :

| Emoji | Utilisation |
|-------|-------------|
| 📨 | Messagerie / Menu principal |
| 🆕 | Créer un compte |
| 🔐 | Se connecter |
| ✉️ | Envoyer un message |
| 📬 | Lire les messages |
| 📜 | Historique |
| 👥 | Liste d'utilisateurs |
| 💬 | Contenu d'un message |
| 📅 | Date/heure |
| ● | Message non lu |
| ✓ | Message lu |
| ⚡ | Actions disponibles |
| ✅ | Succès |
| ❌ | Erreur |
| 📭 | Boîte vide |
| 🚪 | Déconnexion/Quitter |
| 👋 | Au revoir |

---

## 🧠 Objectif Pédagogique

Ce projet met en pratique les concepts fondamentaux de la programmation :

### Concepts Python utilisés

| Concept | Application |
|---------|-------------|
| **POO** | Classes `Utilisateur` et `Message` |
| **Encapsulation** | Attributs et méthodes dans les classes |
| **Listes** | Stockage des messages et utilisateurs |
| **Dictionnaires** | Gestion des utilisateurs par nom |
| **Gestion de fichiers** | Lecture/écriture JSON |
| **Boucles** | Menus et navigation |
| **Conditions** | Validation et contrôle de flux |
| **Gestion d'erreurs** | `try/except` pour les opérations sensibles |
| **Modules** | `json`, `datetime`, `getpass`, `os` |

### Compétences développées

✅ Conception orientée objet  
✅ Gestion de la persistance des données  
✅ Interface utilisateur en terminal  
✅ Validation des entrées utilisateur  
✅ Gestion de l'état d'une application  
✅ Documentation et commentaires  

---

## 📊 Caractéristiques Techniques

| Caractéristique | Détail |
|----------------|--------|
| Langage | Python 3.6+ |
| Lignes de code | ~400 |
| Classes | 2 (Utilisateur, Message) |
| Fonctions | 8 principales |
| Dépendances | 0 (bibliothèque standard uniquement) |
| Format de stockage | JSON (UTF-8) |
| Interface | Terminal interactif |

---

## 🔒 Sécurité

⚠️ **Note importante** : Ce projet est **éducatif**. Les mots de passe sont stockés en clair dans le fichier JSON.

Pour une application réelle, il faudrait :
- Hacher les mots de passe (bcrypt, argon2)
- Utiliser une base de données
- Chiffrer les données sensibles
- Implémenter une authentification token-based

---

## 📝 Structure des Données (JSON)

```json
{
  "utilisateurs": {
    "Asma": {
      "mot_de_passe": "asma123"
    },
    "Hafsa": {
      "mot_de_passe": "hafsa123"
    }
  },
  "messages": [
    {
      "expediteur": "Asma",
      "destinataire": "Hafsa",
      "texte": "Hey ! Regarde ça marche ! 🎉",
      "date": "09/12/2025 15:30",
      "lu": false
    }
  ]
}
```

---

## 🐛 Gestion des Erreurs

Le système gère plusieurs types d'erreurs :

| Situation | Comportement |
|-----------|--------------|
| Utilisateur inexistant | Message d'erreur clair |
| Mot de passe incorrect | Refus de connexion |
| Nom/mot de passe vide | Validation avant création |
| Destinataire invalide | Vérification avant envoi |
| Message vide | Demande de saisie du contenu |
| Fichier JSON corrompu | Gestion de l'exception |

---

## 🎯 Fonctionnalités Futures (Améliorations Possibles)

- [ ] Chiffrement des mots de passe
- [ ] Messages de groupe
- [ ] Pièces jointes
- [ ] Recherche dans les messages
- [ ] Export des conversations
- [ ] Notifications de nouveaux messages
- [ ] Interface graphique (Tkinter/PyQt)
- [ ] Base de données SQLite
- [ ] API REST pour accès distant

---

## 👥 Contributeur

| Nom | Rôle | Contribution |
|-----|------|--------------|
| **Asma KAJEIOU** | Développement / Conception | Architecture du système, classes principales |


---

## 🙏 Remerciements

Merci au professeur pour l'encadrement de ce projet.

---


![Made with Love](https://img.shields.io/badge/Made%20with-Love-ff69b4)
![Open Source](https://img.shields.io/badge/Open%20Source-Yes-brightgreen)
![Python](https://img.shields.io/badge/Language-Python-blue)
![Terminal](https://img.shields.io/badge/Interface-Terminal-black)

---

<div align="center">

**⭐ N'oubliez pas de mettre une étoile si vous aimez le projet ! ⭐**

*Développé avec passion par l'équipe DMify 💙*

</div>
