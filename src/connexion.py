UTILISATEURS = {"admin": "1234"}  # exemple pour les tests

def verifier_connexion(login, mot_de_passe):
    if not login or not mot_de_passe:
        return False
    return UTILISATEURS.get(login) == mot_de_passe