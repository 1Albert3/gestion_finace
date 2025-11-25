# Guide Utilisateur - Groupe Finance

## 1. Installation

Ce logiciel est une application portable fonctionnant avec Python.

### Pré-requis
- Avoir **Python** installé sur l'ordinateur. (Téléchargeable sur [python.org](https://www.python.org/))

### Installation
1. Le fichier `GroupeFinance.exe` est votre logiciel complet.
2. Vous pouvez le déplacer où vous voulez (ex: Sur le Bureau, ou dans un dossier "Logiciels").
3. **Important** : Le fichier de base de données `finance.db` se créera automatiquement à côté de l'exécutable. Si vous changez d'ordinateur, copiez les DEUX fichiers.

## 2. Lancement

1. Double-cliquez simplement sur `GroupeFinance.exe`.
2. L'écran de connexion s'affiche.

## 3. Premier Lancement (Administrateur)

Lors du tout premier lancement, un compte administrateur par défaut est créé automatiquement.

- **Identifiant** : `admin`
- **Mot de passe** : `admin123`

**IMPORTANT** : Connectez-vous immédiatement avec ce compte pour créer les comptes des trésoriers et du Secrétaire Général.

## 4. Gestion des Utilisateurs (Admin)

Une fois connecté en tant qu'Administrateur :
1. Allez dans l'onglet **"Gestion Utilisateurs"**.
2. Remplissez le formulaire "Ajouter un utilisateur" :
   - **Nom** : ex: "Tresorier1"
   - **Mot de passe** : Définissez un mot de passe provisoire.
   - **Rôle** : Choisissez "TRESORIER" ou "SG" (Secrétaire Général).
3. Cliquez sur **Ajouter**.

Vous pouvez également supprimer un utilisateur en le sélectionnant dans la liste et en cliquant sur "Supprimer".

## 5. Utilisation Quotidienne (Trésoriers)

Les Trésoriers ont accès à l'onglet **"Nouvelle Opération"**.

1. **Ajouter une transaction** :
   - Sélectionnez le type (ENTRÉE ou SORTIE).
   - Saisissez le montant (chiffre positif).
   - Ajoutez une description (ex: "Cotisation Membre X").
   - Cliquez sur **Enregistrer**.

2. **Consulter le solde** :
   - Le solde actuel et les totaux sont affichés en haut de la fenêtre.
   - L'historique complet est visible dans l'onglet **"Historique"**.

## 6. Consultation (Secrétaire Général)

Le Secrétaire Général a un accès en **lecture seule**.
- Il peut voir le solde et les totaux.
- Il peut consulter l'historique des transactions.
- Il **ne peut pas** ajouter ni supprimer d'opérations.

## 7. Sauvegarde

Toutes les données sont stockées dans le fichier `finance.db` situé dans le même dossier.
- Pour sauvegarder, copiez simplement ce fichier sur un support externe (Clé USB, Disque dur externe).
