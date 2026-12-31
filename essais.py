def double(x):
    return x * 2

print(double(4))
print(double(10) + 1)
#ecrire une fonction
def double_affiche(x):
    print(x * 2)

def double(x):
    return x * 2
# 8 karja3 
a = double_affiche(4) 
b = double(4)
print("a =", a)
print("b =", b, "et b + 1 =", b + 1)
#print ou return
def prix_et_remise(prix):
    return prix, prix * 0.2 #1prix  prix* 0.2: remise avec20/100
prix, remise = prix_et_remise(100)
print(prix, remise)
#Renvoyer deux valeurs
def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2

print("tout va bien")
#Exercices guidés 
#Q1:Dans le deuxième exemple, pourquoi `a` vaut `None` ? Explique-le avec tes mots
#Q2
def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2

print("tout va bien")

def mention(note):
    if note >= 16:
        return "Très bien"
    elif note >= 14:
        return "Bien"
    elif note >= 12:
        return "Assez bien"
    elif note >= 10:
        return "Passable"
    else:
        return "Insuffisant"
print(mention(15))