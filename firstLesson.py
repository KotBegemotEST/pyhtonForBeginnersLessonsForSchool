print(1+1)
print("1"+"1")
#print("1"+1) # keelatud
# Andme tüübid
# "hello world" - str
# 1 - int
# 1.5 - float

#muutujad
name = "Anton"
perekonnanimi = "Buketov"
print(name+ " " + perekonnanimi)

# luua muutujad film,aasta, rezisöör,näitleja1 ja näitleja2
# tulemus: Film matrix ilmus aastal 1999, rezissöör on wachowski,
# ning peanäitlejad on Keanu Reeves ja Laurence Fishburne
film = "matrix"
year = "1999"
rezisoor = "Wachowski"
naitleja1 = "Keanu Reeves"
naitleja2 = "Laurence Fishburne"
print("Film "+ film + " ilmus aastal "+ year + " rezissöör on " + rezisoor + " ning peanäitlejad on " +", " + naitleja1 + ', '+naitleja2)

lemmikloom = input("Sisesta oma lemmik loom: ")
print("Minu lemmikloom on: " + lemmikloom)

pikkus = input("sisesta pikkus: ")
laius = input("sisesta laius: ")
umbermot = 2 * (pikkus + laius)
pindala = pikkus * laius
print("ümbermõõt: ", umbermot)
print("laius: ", laius)