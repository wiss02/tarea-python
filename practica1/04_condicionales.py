# Sentencias if, elif, else
temperatura = int(input("Indica la temperatura: "))

if temperatura > 28:
    print("Está haciendo calor")
elif temperatura > 20:
    print("Es un día agradable")
elif temperatura > 10:
    print("Hace un poco de frío")
else:
    print("Hace frío, brrrr")

print("Proceso concluido")
