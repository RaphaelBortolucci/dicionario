import random

raças = ["humano", "elfo", "elfo", "meio-org", "gnomo"]
classe = ['guerreiro(a)', 'mago(a)', 'ladino(a)', 'clerigo', "barbaro(a)"]

nome_inicio = ['carlos', 'natasha', 'mario', 'fernada', 'joão']
nome_final = ['silva', 'lopes', 'vieira', 'bennis', 'rocha']

print("--- BEM VINDO A FORJA DE HEROIS ---")
print("estamos criando um novo aventureiro ...")
raça_heroi = random.choice(raças)
classe_heroi = random.choice(classe)
nome_heroi = f"{random.choice(nome_inicio)} {random.choice(nome_final)}"

print('Mochila do heroi')
itens_iniciais = ["Poção de Cura", "Adaga Enferrujada", "Escudo de Madeira",
                  "Maçã", "Mapa Antigo"]

loot = ["poção de cura", "adaga enferrujada", "escudo de madeira", "maçã",
        "mapa antigo"]
mochila_heroi = []
for i in range(3):
    mochila_heroi.append(random.choice(loot))

ficha_final = {
    "nome": nome_heroi,
    "raça": raça_heroi,
    "classe": classe_heroi,
    "força": random.randint(3, 18),
    "inteligencia": random.randint(3, 18),
    "destreza": random.randint(3, 18),
    "carisma": random.randint(3, 18),
    "itens": mochila_heroi
}

print('\n--- ficha pronta ---')
print(f"nome: {ficha_final['nome']}")
print(f"itens: {ficha_final['itens']}")
print(f"raça: {ficha_final['raça']}")
print(f"clase: {ficha_final['classe']}")
print(f"força: {ficha_final['força']}")
print(f"inteligencia: {ficha_final['inteligencia']}")
print(f"destreza: {ficha_final['destreza']}")
print(f"carisma: {ficha_final['carisma']}")
