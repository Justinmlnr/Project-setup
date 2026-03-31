from ChiffreRomain import entier_vers_romain

def test_entier_vers_romain_existing():
    assert entier_vers_romain(5) == "V"
    assert entier_vers_romain(9) == "IX"
    assert entier_vers_romain(10) == "X"
    assert entier_vers_romain(19) == "XIX"
    assert entier_vers_romain(30) == "XXX"
    assert entier_vers_romain(40) == "XL"
    assert entier_vers_romain(50) == "L"
    assert entier_vers_romain(90) == "XC"
    assert entier_vers_romain(100) == "C"