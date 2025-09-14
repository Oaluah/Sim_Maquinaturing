
import json
import sys

def carregar_maquina(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        spec = json.load(f)
    return spec

def carregar_fita(input_path):
    with open(input_path, "r", encoding="utf-8") as f:
        conteudo = f.read().strip()
    return list(conteudo)

def salvar_saida(fita, output_path):
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("".join(fita))

def simular(spec, fita):
    fita = fita[:]  # copia
    pos = 0
    estado = spec["initial"]
    finais = set(spec["final"])
    branco = spec["white"]
    trans = spec["transitions"]

    # transformar transições em dicionário para lookup rápido
    delta = {}
    for t in trans:
        delta[(t["from"], t["read"])] = (t["to"], t["write"], t["dir"])

    # fita infinita à direita
    fita.extend([branco] * 1000)

    while True:
        simbolo = fita[pos] if pos < len(fita) else branco
        chave = (estado, simbolo)

        if chave not in delta:
            # parou sem transição
            return (estado in finais, fita)

        prox_estado, escreve, direcao = delta[chave]
        fita[pos] = escreve
        estado = prox_estado

        if direcao == "R":
            pos += 1
        elif direcao == "L":
            if pos > 0:
                pos -= 1
            else:
                fita.insert(0, branco)
        else:
            raise ValueError("Direção inválida: " + direcao)

        if estado in finais:
            return (True, fita)

def main():
    if len(sys.argv) != 4:
        print("Uso: python turing.py <arquivo_json> <entrada.in> <saida.out>")
        sys.exit(1)

    json_path, input_path, output_path = sys.argv[1], sys.argv[2], sys.argv[3]
    spec = carregar_maquina(json_path)
    fita = carregar_fita(input_path)
    aceito, fita_final = simular(spec, fita)
    salvar_saida(fita_final, output_path)
    print("1" if aceito else "0")

if __name__ == "__main__":
    main()
