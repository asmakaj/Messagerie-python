import json
import os
from datetime import datetime
from getpass import getpass


# ============================================================================
# CLASSE UTILISATEUR
# ============================================================================

class Utilisateur:
    """Un utilisateur du système."""
    
    def __init__(self, nom, mot_de_passe):
        self.nom = nom
        self.mot_de_passe = mot_de_passe
        self.messages = []  # Liste des messages reçus


# ============================================================================
# CLASSE MESSAGE
# ============================================================================

class Message:
    """Un message envoyé entre deux utilisateurs."""
    
    def __init__(self, expediteur, destinataire, texte):
        self.expediteur = expediteur
        self.destinataire = destinataire
        self.texte = texte
        self.date = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.lu = False  # Non lu par défaut


# ============================================================================
# FONCTIONS PRINCIPALES
# ============================================================================

def charger_donnees():
    """Charge les utilisateurs et messages depuis le fichier JSON."""
    if not os.path.exists("donnees.json"):
        return {}, []
    
    with open("donnees.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    
    # Recréer les utilisateurs
    utilisateurs = {}
    for nom, info in data["utilisateurs"].items():
        user = Utilisateur(nom, info["mot_de_passe"])
        utilisateurs[nom] = user
    
    # Recréer les messages
    tous_messages = []
    for msg_data in data["messages"]:
        msg = Message(
            msg_data["expediteur"],
            msg_data["destinataire"],
            msg_data["texte"]
        )
        msg.date = msg_data["date"]
        msg.lu = msg_data["lu"]
        tous_messages.append(msg)
        
        # Ajouter le message à la boîte du destinataire
        if msg.destinataire in utilisateurs:
            utilisateurs[msg.destinataire].messages.append(msg)
    
    return utilisateurs, tous_messages


def sauvegarder_donnees(utilisateurs, tous_messages):
    """Sauvegarde les utilisateurs et messages dans le fichier JSON."""
    data = {
        "utilisateurs": {
            nom: {"mot_de_passe": user.mot_de_passe}
            for nom, user in utilisateurs.items()
        },
        "messages": [
            {
                "expediteur": msg.expediteur,
                "destinataire": msg.destinataire,
                "texte": msg.texte,
                "date": msg.date,
                "lu": msg.lu
            }
            for msg in tous_messages
        ]
    }
    
    with open("donnees.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def creer_compte(utilisateurs, tous_messages):
    """Crée un nouveau compte utilisateur."""
    print("\n🆕 === CRÉER UN COMPTE ===")
    nom = input("Nom d'utilisateur : ").strip()
    
    if not nom:
        print("❌ Le nom ne peut pas être vide.")
        return
    
    if nom in utilisateurs:
        print(f"❌ L'utilisateur '{nom}' existe déjà.")
        return
    
    mot_de_passe = getpass("Mot de passe : ")
    
    if not mot_de_passe:
        print("❌ Le mot de passe ne peut pas être vide.")
        return
    
    utilisateurs[nom] = Utilisateur(nom, mot_de_passe)
    sauvegarder_donnees(utilisateurs, tous_messages)
    print(f"✅ Compte '{nom}' créé avec succès !")


def se_connecter(utilisateurs):
    """Connecte un utilisateur."""
    print("\n🔐 === CONNEXION ===")
    nom = input("Nom d'utilisateur : ").strip()
    
    if nom not in utilisateurs:
        print(f"❌ Utilisateur '{nom}' introuvable.")
        return None
    
    mot_de_passe = getpass("Mot de passe : ")
    
    if utilisateurs[nom].mot_de_passe != mot_de_passe:
        print("❌ Mot de passe incorrect.")
        return None
    
    print(f"✅ Bienvenue {nom} !")
    return utilisateurs[nom]


def envoyer_message(utilisateur_actuel, utilisateurs, tous_messages):
    """Envoie un message à un autre utilisateur."""
    print("\n✉️  === ENVOYER UN MESSAGE ===")
    
    # Afficher les utilisateurs disponibles
    print("\n👥 Utilisateurs disponibles :")
    for nom in utilisateurs.keys():
        if nom != utilisateur_actuel.nom:
            print(f"  • {nom}")
    
    destinataire = input("\nDestinataire : ").strip()
    
    if destinataire not in utilisateurs:
        print(f"❌ L'utilisateur '{destinataire}' n'existe pas.")
        return
    
    if destinataire == utilisateur_actuel.nom:
        print("❌ Vous ne pouvez pas vous envoyer un message.")
        return
    
    print("\n💬 Écrivez votre message (ligne vide pour terminer) :")
    lignes = []
    while True:
        ligne = input()
        if not ligne:
            break
        lignes.append(ligne)
    
    texte = "\n".join(lignes)
    
    if not texte.strip():
        print("❌ Le message est vide.")
        return
    
    # Créer et enregistrer le message
    msg = Message(utilisateur_actuel.nom, destinataire, texte)
    tous_messages.append(msg)
    utilisateurs[destinataire].messages.append(msg)
    
    sauvegarder_donnees(utilisateurs, tous_messages)
    print(f"✅ Message envoyé à {destinataire} !")


def lire_messages(utilisateur_actuel, utilisateurs, tous_messages):
    """Affiche les messages reçus."""
    print("\n📬 === MES MESSAGES ===")
    
    if not utilisateur_actuel.messages:
        print("📭 Aucun message.")
        return
    
    # Afficher les messages
    for i, msg in enumerate(utilisateur_actuel.messages, 1):
        statut = "✓" if msg.lu else "●"
        print(f"\n[{i}] {statut} De: {msg.expediteur} | 📅 {msg.date}")
        print(f"    💬 {msg.texte}")
    
    # Actions
    print("\n⚡ Actions : [numéro] m (marquer lu) | [numéro] s (supprimer) | [Entrée] (retour)")
    action = input("Votre choix : ").strip()
    
    if not action:
        return
    
    parties = action.split()
    if len(parties) != 2:
        print("❌ Format invalide. Exemple : '1 m'")
        return
    
    try:
        numero = int(parties[0]) - 1
        commande = parties[1].lower()
        
        if numero < 0 or numero >= len(utilisateur_actuel.messages):
            print("❌ Numéro invalide.")
            return
        
        if commande == "m":
            utilisateur_actuel.messages[numero].lu = True
            sauvegarder_donnees(utilisateurs, tous_messages)
            print("✅ Message marqué comme lu.")
        
        elif commande == "s":
            msg_supprime = utilisateur_actuel.messages.pop(numero)
            tous_messages.remove(msg_supprime)
            sauvegarder_donnees(utilisateurs, tous_messages)
            print("✅ Message supprimé.")
        
        else:
            print("❌ Commande inconnue. Utilisez 'm' ou 's'.")
    
    except ValueError:
        print("❌ Format invalide.")


def voir_historique(utilisateur_actuel, tous_messages):
    """Affiche l'historique des messages."""
    print("\n📜 === HISTORIQUE ===")
    
    # Récupérer les messages envoyés ou reçus
    historique = [
        msg for msg in tous_messages
        if msg.expediteur == utilisateur_actuel.nom or msg.destinataire == utilisateur_actuel.nom
    ]
    
    if not historique:
        print("📭 Aucun message dans l'historique.")
        return
    
    # Option de filtrage
    print("\n1. 📋 Tout voir")
    print("2. 🔍 Filtrer par utilisateur")
    choix = input("Votre choix : ").strip()
    
    if choix == "2":
        utilisateur_filtre = input("Nom de l'utilisateur : ").strip()
        historique = [
            msg for msg in historique
            if msg.expediteur == utilisateur_filtre or msg.destinataire == utilisateur_filtre
        ]
    
    if not historique:
        print("📭 Aucun message trouvé.")
        return
    
    # Afficher l'historique
    print("\n" + "="*60)
    for msg in historique:
        direction = "→" if msg.expediteur == utilisateur_actuel.nom else "←"
        autre = msg.destinataire if msg.expediteur == utilisateur_actuel.nom else msg.expediteur
        print(f"\n📅 {msg.date} {direction} {autre}")
        print(f"  💬 {msg.texte}")
    print("="*60)


# ============================================================================
# MENU PRINCIPAL
# ============================================================================

def menu_utilisateur(utilisateur_actuel, utilisateurs, tous_messages):
    """Menu une fois connecté."""
    while True:
        print(f"\n{'='*50}")
        print(f"📨 Menu de {utilisateur_actuel.nom}")
        print(f"{'='*50}")
        print("1. ✉️  Envoyer un message")
        print("2. 📬 Lire mes messages")
        print("3. 📜 Voir l'historique")
        print("4. 🚪 Se déconnecter")
        print("="*50)
        
        choix = input("Votre choix : ").strip()
        
        if choix == "1":
            envoyer_message(utilisateur_actuel, utilisateurs, tous_messages)
        elif choix == "2":
            lire_messages(utilisateur_actuel, utilisateurs, tous_messages)
        elif choix == "3":
            voir_historique(utilisateur_actuel, tous_messages)
        elif choix == "4":
            print(f"👋 À bientôt {utilisateur_actuel.nom} !")
            break
        else:
            print("❌ Choix invalide.")


def menu_principal():
    """Menu principal de l'application."""
    print("\n" + "="*50)
    print("  📨 SYSTÈME DE MESSAGERIE")
    print("="*50)
    
    # Charger les données
    utilisateurs, tous_messages = charger_donnees()
    
    while True:
        print("\n" + "="*50)
        print("1. 🆕 Créer un compte")
        print("2. 🔐 Se connecter")
        print("3. 🚪 Quitter")
        print("="*50)
        
        choix = input("Votre choix : ").strip()
        
        if choix == "1":
            creer_compte(utilisateurs, tous_messages)
        
        elif choix == "2":
            utilisateur_actuel = se_connecter(utilisateurs)
            if utilisateur_actuel:
                menu_utilisateur(utilisateur_actuel, utilisateurs, tous_messages)
        
        elif choix == "3":
            print("\n👋 Au revoir !")
            break
        
        else:
            print("❌ Choix invalide.")


# ============================================================================
# DÉMO (optionnel)
# ============================================================================

def creer_demo():
    """Crée des utilisateurs et messages de démonstration."""
    print("\n🎬 Création de la démo...")
    
    utilisateurs, tous_messages = charger_donnees()
    
    # Créer les comptes
    utilisateurs["Asma"] = Utilisateur("Asma", "asma123")
    utilisateurs["Hafsa"] = Utilisateur("Hafsa", "hafsa123")
    utilisateurs["Alaa"] = Utilisateur("Alaa", "alaa123")
    
    # Messages entre elles
    messages_demo = [
        ("Asma", "Hafsa", "Hey ! Regarde ça marche ! 🎉"),
        ("Asma", "Alaa", "J'ai testé le système de messagerie, c'est cool !"),
        ("Hafsa", "Asma", "Trop bien ! Je viens de recevoir ton message 😊"),
        ("Hafsa", "Alaa", "Tu as vu le projet ? C'est génial !"),
        ("Alaa", "Asma", "Merci de m'avoir montré ! Ça fonctionne super bien 👍"),
        ("Alaa", "Hafsa", "Oui j'ai vu ! On peut même envoyer des emojis 🚀"),
    ]
    
    for expediteur, destinataire, texte in messages_demo:
        msg = Message(expediteur, destinataire, texte)
        tous_messages.append(msg)
        utilisateurs[destinataire].messages.append(msg)
    
    sauvegarder_donnees(utilisateurs, tous_messages)
    
    print("✅ Démo créée !")
    print("\n📋 Comptes disponibles :")
    print("   • Asma (mot de passe : asma123)")
    print("   • Hafsa (mot de passe : hafsa123)")
    print("   • Alaa (mot de passe : alaa123)")
    print("\n💡 Relancez le programme et connectez-vous !")


# ============================================================================
# DÉMARRAGE
# ============================================================================

if __name__ == "__main__":
    import sys
    
    # Si on lance avec --demo, créer la démo
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        creer_demo()
    else:
        try:
            menu_principal()
        except KeyboardInterrupt:
            print("\n\n👋 Au revoir !")