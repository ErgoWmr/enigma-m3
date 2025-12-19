Machine Enigma M3


Implémentation en Python de la machine de chiffrement Enigma M3 utilisée par

la Wehrmacht pendant la Seconde Guerre mondiale.

Projet réalisé par Younes - Master 2 Data Science - 2025


---

📋 Fonctionnalités

- ✅ 5 rotors historiques (I, II, III, IV, V)

- ✅ 2 réflecteurs (B, C)

- ✅ Plugboard configurable (max 10 paires)

- ✅ Interface en ligne de commande intuitive

- ✅ Chiffrement/déchiffrement réversible


---

🚀 Installation

Prérequis

- Python 3.6 ou supérieur

- Aucune bibliothèque externe nécessaire

Télécharger le projet


Option 1 : Avec Git


	git clone https://github.com/ton-username/enigma-m3.git
	cd enigma-m3

Option 2 : Sans Git


1. Cliquer sur le bouton vert "Code" en haut de la page

2. Cliquer sur "Download ZIP"

3. Dézipper le fichier

4. Ouvrir un terminal dans le dossier


---

💻 Lancement du programme

Méthode 1 : Ligne de commande (recommandé)


Windows :


	py Enigma.py

Mac/Linux :


	python3 Enigma.py


---

Méthode 2 : Avec un IDE (Spyder, PyCharm, VS Code)

1. Ouvrir le fichier Enigma.py dans votre IDE

2. Cliquer sur le bouton Run (▶️) ou appuyer sur F5

3. L'interface s'affiche dans la console intégrée


---

Méthode 3 : Double-clic (Windows uniquement)

1. Clic droit sur Enigma.py → Ouvrir avec → Python

2. Une fenêtre de terminal s'ouvre avec le programme

Note : La fenêtre peut se fermer rapidement en cas d'erreur. Privilégiez

la Méthode 1 ou 2 pour voir les messages d'erreur.


---

🎮 Utilisation

Navigation dans les menus


Le programme propose 3 options principales :


	--- MENU PRINCIPAL ---
	1. Paramètres
	2. Encrypter
	3. Décrypter
	0. Quitter


- Tapez le chiffre correspondant à votre choix

- Appuyez sur Entrée pour valider

- Suivez les instructions à l'écran

Configuration des paramètres

1. Choisir les rotors

- Entrez 3 rotors parmi : I, II, III, IV, V

- Ordre : Gauche → Droite

- Exemple : III I II

2. Positions de départ

- 3 lettres de A à Z

- Exemple : AAA ou QWE

3. Réglages des anneaux

- 3 nombres de 0 à 25

- Exemple : 0 0 0 ou 1 5 10

4. Réflecteur

- Choix : B ou C

5. Plugboard

- Paires de lettres (max 10)

- Exemple : AB CD EF GH

- Laisser vide pour aucune connexion


---

📖 Exemple d'utilisation

Chiffrement simple

	Configuration :
	- Rotors : I II III
	- Positions : AAA
	- Réglages des anneaux : 0 0 0
	- Plugboard : (vide)
	
	Message : HELLOWORLD
	Chiffré : ILBDAAMTAZ

Déchiffrement


Important : Utilisez la même configuration initiale que pour le

chiffrement.


1. Menu → Paramètres → Configurer exactement comme pour le chiffrement

2. Menu → Décrypter

3. Entrez le message chiffré : ILBDAAMTAZ

4. Résultat : HELLOWORLD


---

🧪 Test de vérification


Pour vérifier que le programme fonctionne correctement :


	Configuration :
	- Rotors : I II III
	- Positions : AAA
	- Réglages des anneaux : 0 0 0
	- Plugboard : (vide)
	
	Input  : AAAAA
	Output : BDZGO (attendu)

Si vous obtenez BDZGO, le programme fonctionne parfaitement ! ✅


---

🔧 Dépannage

Erreur : "Python est introuvable"


Solution 1 : Utilisez py au lieu de python


	py Enigma.py

Solution 2 : Installez Python


1. Téléchargez sur python.org/downloads

2. Cochez "Add Python to PATH" pendant l'installation

3. Redémarrez votre terminal

4. Réessayez

Solution 3 : Utilisez un IDE (Spyder, VS Code, PyCharm)


---

Le programme se ferme immédiatement


Lancez depuis un terminal ouvert (pas par double-clic) pour voir les erreurs.


---

Caractères bizarres dans le terminal


Le terminal ne supporte pas l'UTF-8. Les fonctionnalités restent identiques,

seul l'affichage des caractères spéciaux est affecté.


---

👤 Auteur


Younes

Master 2 Data Science

Apprenti dans un réseau de santé

Projet pédagogique - Décembre 2025


---

📄 Licence


Projet éducatif - Libre d'utilisation pour l'enseignement et l'apprentissage.