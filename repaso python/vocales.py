palabra = input("Ingresa una palabra >").lower()

a_vocal=e_vocal=i_vocal=o_vocal=u_vocal=0

for i in palabra:
    if i == "a" or i == "á":
        a_vocal += 1
    if i == "e" or i == "é":
        e_vocal += 1
    if i == "i" or i == "í":
        i_vocal += 1
    if i == "o" or i == "ó":
        o_vocal += 1
    if i == "u" or i == "ú":
        u_vocal += 1

total = a_vocal + e_vocal + i_vocal + o_vocal + u_vocal

print(f"En total, la palabra que ingresaste tiene {total} vocales")
print(f"La palabra que ingrsaste tiene {a_vocal} veces la vocal a")
print(f"La palabra que ingrsaste tiene {e_vocal} veces la vocal e")
print(f"La palabra que ingrsaste tiene {i_vocal} veces la vocal i")
print(f"La palabra que ingrsaste tiene {o_vocal} veces la vocal o")
print(f"La palabra que ingrsaste tiene {u_vocal} veces la vocal u")