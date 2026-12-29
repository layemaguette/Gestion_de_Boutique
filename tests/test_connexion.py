from src.connexion import verifier_connexion

def test_connexion_valide():
    assert verifier_connexion("admin", "1234") is True

def test_connexion_mauvais_mdp():
    assert verifier_connexion("admin", "0000") is False