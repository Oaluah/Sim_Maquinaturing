
# Simulador de Máquina de Turing

Este projeto implementa um simulador de Máquina de Turing em Python.

## Estrutura

- `turing.py`: simulador principal.
- Arquivos `.json`: definem a especificação da máquina (estados, transições, estado inicial e finais).
- Arquivos `.in`: fitas de entrada para a simulação.
- Arquivos `.out`: fitas de saída resultantes.

## Uso

```bash
python turing.py <arquivo_json> <entrada.in> <saida.out>
```

Exemplo:

```bash
python turing.py duplo_bal.json duplobal2.in saida2.out
python turing.py duplo_bal.json duplobal3.in saida3.out
```

O programa imprime no terminal `1` se a entrada for aceita ou `0` se rejeitada, e salva a fita final no arquivo de saída.
