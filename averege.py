from dataclasses import dataclass
from statistics import median


@dataclass
class ResultadoMedia:
    quantidade: int
    media_simples: float
    media_ponderada: float
    mediana: float
    menor: float
    maior: float
    situacao: str


def calcular_boletim(
    notas: list[float],
    pesos: list[float] | None = None,
    nota_minima: float = 0.0,
    nota_maxima: float = 10.0,
    corte_aprovacao: float = 7.0,
) -> ResultadoMedia:
    if not notas:
        raise ValueError("A lista de notas não pode estar vazia.")

    for nota in notas:
        if not (nota_minima <= nota <= nota_maxima):
            raise ValueError(f"Nota fora do intervalo permitido: {nota}")

    if pesos is None:
        pesos = [1.0] * len(notas)

    if len(pesos) != len(notas):
        raise ValueError("A quantidade de pesos deve ser igual à de notas.")

    soma_pesos = sum(pesos)
    if soma_pesos <= 0:
        raise ValueError("A soma dos pesos deve ser maior que zero.")

    media_simples = sum(notas) / len(notas)
    media_ponderada = sum(n * p for n, p in zip(notas, pesos)) / soma_pesos

    if media_ponderada >= corte_aprovacao:
        situacao = "Aprovado"
    elif media_ponderada >= corte_aprovacao - 2.0:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    return ResultadoMedia(
        quantidade=len(notas),
        media_simples=round(media_simples, 2),
        media_ponderada=round(media_ponderada, 2),
        mediana=round(median(notas), 2),
        menor=min(notas),
        maior=max(notas),
        situacao=situacao,
    )


# Exemplo de uso
notas = [7.0, 9.0, 6.5, 8.0]
pesos = [1, 2, 1, 2]

resultado = calcular_boletim(notas, pesos=pesos)
print(resultado)