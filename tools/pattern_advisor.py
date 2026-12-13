#!/usr/bin/env python3
"""Rule-based Java design-pattern triage. Standard library only."""
from __future__ import annotations

import argparse
import json
import re
import sys
from typing import Any

PATTERNS: dict[str, dict[str, Any]] = {
    "Strategy": {
        "intent": "Encapsular algoritmos ou comportamentos intercambiáveis.",
        "signals": ["algoritmos diferentes", "comportamentos diferentes", "variar comportamento", "intercambi", "regra de cálculo", "formas de calcular", "different algorithms", " interchangeable", "pricing rules", "payment methods"],
        "benefits": "Permite selecionar e testar cada comportamento sem concentrar condicionais no cliente.",
        "tradeoff": "Aumenta a quantidade de classes ou componentes e exige definir como a estratégia será escolhida.",
        "avoid": "Evite quando existe apenas uma variação estável ou quando uma condição simples é suficiente.",
    },
    "Facade": {
        "intent": "Oferecer uma interface simples para coordenar subsistemas.",
        "signals": ["simplificar chamada", "simplificar acesso", "muitos subsistemas", "vários serviços", "orquestrar serviços", "complexidade de integração", "complex subsystem", "multiple services", "unified interface"],
        "benefits": "Reduz o conhecimento que o cliente precisa ter sobre os subsistemas.",
        "tradeoff": "Pode concentrar responsabilidades demais se a fachada crescer sem limites.",
        "avoid": "Evite transformar a fachada em um serviço monolítico que concentra toda a lógica de negócio.",
    },
    "Singleton": {
        "intent": "Controlar uma única instância compartilhada dentro de um escopo definido.",
        "signals": ["instância única", "uma única instância", "recurso compartilhado global", "single instance", "one shared instance"],
        "benefits": "Centraliza o acesso a um recurso que realmente precisa ter identidade única.",
        "tradeoff": "Introduz estado global, dificulta testes e pode criar problemas de concorrência e ciclo de vida.",
        "avoid": "Prefira injeção de dependência quando o objetivo for apenas compartilhar um serviço.",
    },
    "Factory": {
        "intent": "Encapsular a decisão de qual implementação concreta criar.",
        "signals": ["criação de objetos", "instanciar classes", "tipo concreto varia", "escolher implementação", "object creation", "create different implementations"],
        "benefits": "Desacopla o cliente das classes concretas e centraliza regras de criação.",
        "tradeoff": "Adiciona uma camada e pode ser desnecessária para construções triviais.",
        "avoid": "Não crie uma fábrica se o construtor direto continuar simples e estável.",
    },
    "Builder": {
        "intent": "Separar a construção passo a passo de objetos complexos.",
        "signals": ["muitos parâmetros", "parâmetros opcionais", "objeto complexo", "construção em etapas", "many optional fields", "complex object construction"],
        "benefits": "Melhora legibilidade e reduz erros em construtores extensos.",
        "tradeoff": "Adiciona código auxiliar e pode ser excessivo para objetos pequenos.",
        "avoid": "Evite para objetos simples com poucos campos obrigatórios.",
    },
    "Adapter": {
        "intent": "Converter uma interface existente para outra esperada pelo cliente.",
        "signals": ["interfaces incompatíveis", "integrar legado", "compatibilizar api", "converter interface", "legacy integration", "incompatible interfaces"],
        "benefits": "Permite reutilizar componentes sem alterar diretamente o código legado ou externo.",
        "tradeoff": "Pode acumular conversões e esconder diferenças importantes entre contratos.",
        "avoid": "Não use para mascarar incompatibilidades sem mapear semântica e erros.",
    },
    "Observer": {
        "intent": "Notificar múltiplos interessados quando um estado ou evento muda.",
        "signals": ["notificar vários", "notificação de eventos", "assinantes", "inscritos", "event listeners", "notify subscribers", "publish subscribe"],
        "benefits": "Desacopla quem publica eventos de quem reage a eles.",
        "tradeoff": "Pode dificultar rastreamento de fluxo, ordenação e tratamento de falhas.",
        "avoid": "Evite quando uma chamada direta for mais clara e suficiente.",
    },
    "Decorator": {
        "intent": "Adicionar responsabilidades a um objeto por composição.",
        "signals": ["adicionar comportamento dinamicamente", "responsabilidades adicionais", "combinar funcionalidades", "wrap object", "add behavior dynamically"],
        "benefits": "Combina extensões sem criar subclasses para cada combinação.",
        "tradeoff": "Múltiplas camadas podem dificultar depuração e inspeção.",
        "avoid": "Evite quando uma composição simples ou configuração resolver melhor.",
    },
}

def rank_patterns(problem: str, limit: int = 3) -> dict[str, Any]:
    normalized = re.sub(r"\s+", " ", problem.lower()).strip()
    if not normalized:
        raise ValueError("Informe uma descrição não vazia em --problem.")

    results = []
    for name, spec in PATTERNS.items():
        hits = [signal.strip() for signal in spec["signals"] if signal.strip() in normalized]
        if hits:
            results.append({
                "pattern": name,
                "score": len(hits),
                "matched_signals": hits,
                "intent": spec["intent"],
                "benefits": spec["benefits"],
                "tradeoff": spec["tradeoff"],
                "avoid_when": spec["avoid"],
            })

    results.sort(key=lambda item: (-item["score"], item["pattern"]))
    results = results[:max(1, limit)]
    if not results:
        return {
            "status": "inconclusive",
            "message": "Nenhum sinal conhecido foi identificado. Descreva o ponto de mudança, a responsabilidade e a restrição arquitetural.",
            "recommendations": [],
            "note": "Triagem heurística; não equivale a uma revisão de código.",
        }

    top_score = results[0]["score"]
    for item in results:
        item["relative_strength"] = round(item["score"] / top_score, 2)
    return {
        "status": "candidate_patterns",
        "recommendations": results,
        "note": "A pontuação representa correspondência textual, não probabilidade nem prova de adequação. Confirme a recomendação com análise do contexto e testes.",
    }

def main() -> int:
    parser = argparse.ArgumentParser(description="Triagem de padrões de projeto para cenários Java.")
    parser.add_argument("--problem", required=True, help="Descrição do problema arquitetural.")
    parser.add_argument("--limit", type=int, default=3, help="Número máximo de padrões candidatos.")
    parser.add_argument("--json", action="store_true", help="Imprime JSON estruturado.")
    args = parser.parse_args()
    try:
        result = rank_patterns(args.problem, args.limit)
    except ValueError as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif result["recommendations"]:
        print("Padrões candidatos — valide com o contexto e os testes:\n")
        for index, item in enumerate(result["recommendations"], 1):
            print(f"{index}. {item['pattern']} (força relativa: {item['relative_strength']})")
            print(f"   Intenção: {item['intent']}")
            print(f"   Benefício: {item['benefits']}")
            print(f"   Trade-off: {item['tradeoff']}")
            print(f"   Evite quando: {item['avoid_when']}\n")
        print(result["note"])
    else:
        print(result["message"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
