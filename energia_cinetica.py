#Energia cinetica = 1/2 * masa * velocidad**2
mass = float(input("Masa(kg): "))
speed = float(input("Velocidad(m/s): "))

kinetic_energy = 0.5 * mass * speed**2
message = f"La energía cinética es de {kinetic_energy} Julios"
print(message)
