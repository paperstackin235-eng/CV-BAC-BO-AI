import json
from datetime import datetime

ARQUIVO = "historico.json"


def analisar_resultado(azuis, vermelhos):
    if len(azuis) != 3 or len(vermelhos) != 3:
        raise ValueError("Cada lado precisa de 3 dados.")

    if any(dado < 1 or dado > 6 for dado in azuis + vermelhos):
        raise ValueError("Cada dado deve estar entre 1 e 6.")

    total_azul = sum(azuis)
    total_vermelho = sum(vermelhos)

    if total_azul > total_vermelho:
        resultado = "PLAYER"
    elif total_vermelho > total_azul:
        resultado = "BANKER"
    else:
        resultado = "TIE"

    return resultado, total_azul, total_vermelho


def guardar_ronda(azuis, vermelhos):
    resultado, total_azul, total_vermelho=analisar_resultado(azuis, vermelhos)
    print("Azul:", total_azul, "| Vermelho:", total_vermelho)
    mostrar_estatisticas()
   


    ronda = {
        "data": datetime.now().isoformat(),
        "azuis": azuis,
        "vermelhos": vermelhos,
        "total_azul": total_azul,
        "total_vermelho": total_vermelho,
        "resultado": resultado
    }

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as ficheiro:
            historico = json.load(ficheiro)
    except FileNotFoundError:
        historico = []

    historico.append(ronda)

    with open(ARQUIVO, "w", encoding="utf-8") as ficheiro:
        json.dump(historico, ficheiro, indent=4)

    print("Resultado:", resultado)
    print("Azul:", total_azul, "| Vermelho:", total_vermelho)
    print("Ronda guardada!")

def mostrar_estatisticas():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as ficheiro:
            historico = json.load(ficheiro)
    except FileNotFoundError:
        historico = []

    total = len(historico)

    print("\n===== ESTATISTICAS CV BAC BO AI =====")
    print("Total de rondas:", total)

    for resultado in ["PLAYER", "BANKER", "TIE"]:
        quantidade = sum(
            1 for ronda in historico
            if ronda["resultado"] == resultado
        )
        percentagem = quantidade / total * 100 if total else 0
        print(f"{resultado}: {quantidade} ({percentagem:.1f}%)")

    print("====================================")
if __name__ == "__main__":
    print("CV BAC BO AI 🤖")
    print("Motor de análise iniciado!")

    while True:
        print("\n--- NOVA RONDA ---")

        entrada_azul = input("3 dados AZUIS (ex: 2 4 6): ")
        entrada_vermelho = input("3 dados VERMELHOS (ex: 1 3 5): ")

        try:
            azuis = [int(x) for x in entrada_azul.split()]
            vermelhos = [int(x) for x in entrada_vermelho.split()]

            guardar_ronda(azuis, vermelhos)

        except ValueError as erro:
            print("Erro:", erro)

        continuar = input("Registar outra ronda? (s/n): ")

        if continuar.lower() != "s":
            print("CV BAC BO AI encerrado!")
            break