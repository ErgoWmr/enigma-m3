class Rotor:
    def __init__(self, wiring, notch, position=0, ring=0):
        self.wiring = wiring
        self.wiring_inv = self._invert_wiring(wiring)
        self.notch = notch
        self.position = position
        self.ring = ring
    
    def _invert_wiring(self, wiring):
        inv = [''] * 26
        for i, c in enumerate(wiring):
            inv[ord(c) - ord('A')] = chr(i + ord('A'))
        return ''.join(inv)
    
    def step(self):
        self.position = (self.position + 1) % 26
    
    def at_notch(self):
        return chr(self.position + ord('A')) == self.notch
    
    def encode_forward(self, index):
        shift = self.position - self.ring
        index = (index + shift) % 26
        letter = self.wiring[index]
        index = (ord(letter) - ord('A') - shift) % 26
        return index
    
    def encode_backward(self, index):
        shift = self.position - self.ring
        index = (index + shift) % 26
        letter = self.wiring_inv[index]
        index = (ord(letter) - ord('A') - shift) % 26
        return index


class Enigma:
    ROTORS = {
        'I':   ('EKMFLGDQVZNTOWYHXUSPAIBRCJ', 'Q'),
        'II':  ('AJDKSIRUXBLHWTMCQGZNPYFVOE', 'E'),
        'III': ('BDFHJLCPRTXVZNYEIWGAKMUSQO', 'V'),
        'IV':  ('ESOVPZJAYQUIRHXLNFTGKDCMWB', 'J'),
        'V':   ('VZBRGITYUPSDNHLXAWMJQOFECK', 'Z'),
    }
    
    REFLECTORS = {
        'B': 'YRUHQSLDPXNGOKMIEBFZCWVJAT',
        'C': 'FVPJIAOYEDRZXWGCTKUQSBNMHL',
    }
    
    def __init__(self):
        self.rotors = []
        self.reflector = 'B'
        self.plugboard = {}
        self.reset_to_defaults()
    
    def reset_to_defaults(self):
        # Configuration par défaut
        self.set_rotors(['I', 'II', 'III'], [0, 0, 0], [0, 0, 0])
        self.reflector = 'B'
        self.plugboard = {}
    
    def set_rotors(self, rotor_choices, positions, rings):
        self.rotors = []
        for i, choice in enumerate(rotor_choices):
            wiring, notch = self.ROTORS[choice]
            self.rotors.append(
                Rotor(wiring, notch, positions[i], rings[i])
            )
    
    def set_plugboard(self, pairs):
        self.plugboard = {}
        for a, b in pairs:
            self.plugboard[a] = b
            self.plugboard[b] = a
    
    def _rotate_rotors(self):
        # Double-stepping
        if self.rotors[1].at_notch():
            self.rotors[1].step()
            self.rotors[0].step()
        elif self.rotors[2].at_notch():
            self.rotors[1].step()
        
        self.rotors[2].step()
    
    def _plugboard_swap(self, letter):
        return self.plugboard.get(letter, letter)
    
    def encrypt_letter(self, letter):
        if not letter.isalpha():
            return letter
        
        letter = letter.upper()
        self._rotate_rotors()
        
        # Plugboard
        letter = self._plugboard_swap(letter)
        index = ord(letter) - ord('A')
        
        # Forward through rotors
        for rotor in reversed(self.rotors):
            index = rotor.encode_forward(index)
        
        # Reflector
        index = ord(self.REFLECTORS[self.reflector][index]) - ord('A')
        
        # Backward through rotors
        for rotor in self.rotors:
            index = rotor.encode_backward(index)
        
        # Plugboard
        letter = chr(index + ord('A'))
        letter = self._plugboard_swap(letter)
        
        return letter
    
    def encrypt_text(self, text):
        return ''.join(self.encrypt_letter(c) for c in text)


def clear_screen():
    print("\n" * 2)


def afficher_config(enigma):
    print("\n=== CONFIGURATION ACTUELLE ===")
    rotor_names = ['I', 'II', 'III', 'IV', 'V']
    rotors_config = []
    for i, rotor in enumerate(enigma.rotors):
        for name, (wiring, notch) in enigma.ROTORS.items():
            if wiring == rotor.wiring:
                rotors_config.append(name)
                break
    
    print(f"Rotors (G→D): {' - '.join(rotors_config)}")
    print(f"Positions: {[chr(r.position + ord('A')) for r in enigma.rotors]}")
    print(f"Réglage des anneaux: {[r.ring for r in enigma.rotors]}")
    print(f"Réflecteur: {enigma.reflector}")
    
    if enigma.plugboard:
        pairs = []
        seen = set()
        for a, b in enigma.plugboard.items():
            if a not in seen:
                pairs.append(f"{a}{b}")
                seen.add(a)
                seen.add(b)
        print(f"Plugboard: {' '.join(pairs)}")
    else:
        print("Plugboard: Aucune connexion")
    print("=" * 30)


def menu_parametres(enigma):
    while True:
        clear_screen()
        afficher_config(enigma)
        print("\n--- PARAMÈTRES ---")
        print("1. Choisir les rotors")
        print("2. Positions de départ")
        print("3. Paramètres des anneaux")
        print("4. Réflecteur")
        print("5. Plugboard")
        print("0. Retour")
        
        choix = input("\nChoix: ").strip()
        
        if choix == '1':
            print("\nRotors disponibles: I, II, III, IV, V")
            print("Entrez 3 rotors séparés par des espaces (Gauche→Droite)")
            print("Exemple: III I II")
            rotors_input = input("> ").strip().upper().split()
            
            if len(rotors_input) == 3 and all(
                r in enigma.ROTORS for r in rotors_input
            ):
                positions = [r.position for r in enigma.rotors]
                rings = [r.ring for r in enigma.rotors]
                enigma.set_rotors(rotors_input, positions, rings)
                print("✓ Rotors configurés")
            else:
                print("✗ Configuration invalide")
            input("\nAppuyez sur Entrée...")
        
        elif choix == '2':
            print("\nPositions actuelles:", 
                  [chr(r.position + ord('A')) for r in enigma.rotors])
            print("Entrez 3 lettres (A-Z) pour les positions (G→D)")
            print("Exemple: AAA ou QWE")
            pos_input = input("> ").strip().upper()
            
            if len(pos_input) == 3 and all(c.isalpha() for c in pos_input):
                positions = [ord(c) - ord('A') for c in pos_input]
                rotor_choices = []
                for rotor in enigma.rotors:
                    for name, (wiring, _) in enigma.ROTORS.items():
                        if wiring == rotor.wiring:
                            rotor_choices.append(name)
                            break
                rings = [r.ring for r in enigma.rotors]
                enigma.set_rotors(rotor_choices, positions, rings)
                print("✓ Positions configurées")
            else:
                print("✗ Format invalide")
            input("\nAppuyez sur Entrée...")
        
        elif choix == '3':
            print("\nParamètres des anneaux actuels:", 
                  [r.ring for r in enigma.rotors])
            print("Entrez 3 nombres (0-25) séparés par des espaces")
            print("Exemple: 0 0 0 ou 1 5 10")
            rings_input = input("> ").strip().split()
            
            try:
                rings = [int(r) for r in rings_input]
                if len(rings) == 3 and all(0 <= r <= 25 for r in rings):
                    rotor_choices = []
                    for rotor in enigma.rotors:
                        for name, (wiring, _) in enigma.ROTORS.items():
                            if wiring == rotor.wiring:
                                rotor_choices.append(name)
                                break
                    positions = [r.position for r in enigma.rotors]
                    enigma.set_rotors(rotor_choices, positions, rings)
                    print("✓ Anneaux configurés")
                else:
                    print("✗ Valeurs invalides")
            except ValueError:
                print("✗ Format invalide")
            input("\nAppuyez sur Entrée...")
        
        elif choix == '4':
            print("\nRéflecteurs disponibles: B, C")
            print(f"Actuel: {enigma.reflector}")
            ref = input("Nouveau réflecteur: ").strip().upper()
            
            if ref in enigma.REFLECTORS:
                enigma.reflector = ref
                print("✓ Réflecteur configuré")
            else:
                print("✗ Réflecteur invalide")
            input("\nAppuyez sur Entrée...")
        
        elif choix == '5':
            print("\nEntrez les paires de lettres (max 10)")
            print("Format: AB CD EF ou laissez vide pour effacer")
            print("Exemple: AB CD EF GH")
            pairs_input = input("> ").strip().upper()
            
            if not pairs_input:
                enigma.set_plugboard([])
                print("✓ Plugboard effacé")
            else:
                pairs_list = pairs_input.split()
                valid = True
                pairs = []
                letters_used = set()
                
                for pair in pairs_list:
                    if len(pair) != 2 or not pair.isalpha():
                        valid = False
                        break
                    if pair[0] in letters_used or pair[1] in letters_used:
                        print("✗ Une lettre ne peut être utilisée "
                              "qu'une fois")
                        valid = False
                        break
                    letters_used.add(pair[0])
                    letters_used.add(pair[1])
                    pairs.append((pair[0], pair[1]))
                
                if valid and len(pairs) <= 10:
                    enigma.set_plugboard(pairs)
                    print("✓ Plugboard configuré")
                elif not valid:
                    print("✗ Configuration invalide")
                else:
                    print("✗ Maximum 10 paires")
            input("\nAppuyez sur Entrée...")
        
        elif choix == '0':
            break


def menu_principal():
    enigma = Enigma()
    
    while True:
        clear_screen()
        print("╔═══════════════════════════╗")
        print("║   MACHINE ENIGMA          ║")
        print("╚═══════════════════════════╝")
        afficher_config(enigma)
        print("\n--- MENU PRINCIPAL ---")
        print("1. Paramètres")
        print("2. Encrypter")
        print("3. Décrypter")
        print("0. Quitter")
        
        choix = input("\nChoix: ").strip()
        
        if choix == '1':
            menu_parametres(enigma)
        
        elif choix == '2' or choix == '3':
            action = "Encrypter" if choix == '2' else "Décrypter"
            clear_screen()
            afficher_config(enigma)
            print(f"\n--- {action.upper()} ---")
            print("Entrez votre texte (lettres uniquement):")
            texte = input("> ").strip()
            
            if texte:
                # Sauvegarder la config pour décryptage
                positions_init = [r.position for r in enigma.rotors]
                
                resultat = enigma.encrypt_text(texte)
                
                print(f"\nRésultat: {resultat}")
                
                # Restaurer positions pour décryptage
                rotor_choices = []
                for rotor in enigma.rotors:
                    for name, (wiring, _) in enigma.ROTORS.items():
                        if wiring == rotor.wiring:
                            rotor_choices.append(name)
                            break
                rings = [r.ring for r in enigma.rotors]
                enigma.set_rotors(rotor_choices, positions_init, rings)
            
            input("\nAppuyez sur Entrée...")
        
        elif choix == '0':
            print("\nAu revoir!")
            break


if __name__ == "__main__":
    menu_principal()
