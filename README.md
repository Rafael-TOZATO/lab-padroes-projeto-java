<div align="center">

![Explorando Padrões de Projeto na Prática com Java](./padroes-de-projeto-java-animado.gif)

# Java Design Pattern Architect
### Do laboratório GoF a decisões arquiteturais justificadas

[![Java](https://img.shields.io/badge/Java-17%2B-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)](https://www.java.com/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Patterns](https://img.shields.io/badge/Design_Patterns-GoF-2563EB?style=for-the-badge)](#padrões-no-laboratório)
[![Tests](https://img.shields.io/badge/Tests-Unittest-16A34A?style=for-the-badge)](#validação)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=for-the-badge)](LICENSE)

**DIAGNOSTICAR • COMPARAR • PROJETAR • VALIDAR**

</div>

## Visão geral

Este repositório evoluiu de um laboratório didático de padrões GoF em Java para um recurso operacional de apoio à decisão arquitetural.

O projeto original demonstra **Singleton**, **Strategy** e **Facade** em Java puro. A extensão **Java Design Pattern Architect** acrescenta uma habilidade para agentes de IA e um mecanismo local de triagem baseado em regras, capaz de receber a descrição de um problema e apresentar padrões candidatos, justificativas, benefícios, trade-offs e situações em que cada opção deve ser evitada.

A ferramenta não substitui a análise de requisitos ou a revisão de código. Sua finalidade é acelerar a triagem e estruturar o raciocínio técnico.

## O que a ferramenta faz

- Analisa a descrição textual de um problema arquitetural.
- Identifica sinais associados a oito padrões de projeto.
- Ordena padrões candidatos por correspondência de termos.
- Expõe intenção, benefícios, trade-offs e alertas de uso.
- Produz saída JSON para integração com outros fluxos.
- Pode ser executada localmente sem dependências externas.

## Executar

Requisito: Python 3.10 ou superior.

### Diagnóstico em texto

```bash
python tools/pattern_advisor.py --problem "Tenho diferentes algoritmos de cálculo e preciso variar o comportamento conforme o cliente"
```

### Saída estruturada em JSON

```bash
python tools/pattern_advisor.py --problem "Preciso simplificar o acesso a vários subsistemas" --json
```

### Executar testes

```bash
python -m unittest discover -s tests -v
```

Não há pacotes de terceiros obrigatórios.

## Exemplo de resultado

Entrada:

```text
Tenho diferentes algoritmos de cálculo de preço e preciso alternar a regra conforme o cliente.
```

Resultado esperado da triagem:

- **Strategy:** candidato principal para encapsular algoritmos intercambiáveis.
- Benefício: permite variar o comportamento sem concentrar condicionais no cliente.
- Trade-off: exige definir como cada estratégia será selecionada.
- Validação: verificar se existem variações reais e frequentes que justifiquem a abstração.

A pontuação representa correspondência textual com regras conhecidas. Não é probabilidade, benchmark ou prova de adequação arquitetural.

## Padrões no laboratório

| Padrão | Categoria | Implementação original |
|---|---|---|
| Singleton | Criacional | Lazy, Eager e Lazy Holder |
| Strategy | Comportamental | Interface `Comportamento` e contexto `Robo` |
| Facade | Estrutural | Coordenação dos subsistemas CRM e CEP |

A triagem também considera Factory, Builder, Adapter, Observer e Decorator.

### Observações técnicas importantes

- O Singleton lazy simples do laboratório não é thread-safe.
- O Lazy Holder utiliza inicialização de classe da JVM.
- O exemplo Facade usa dados fixos no serviço de CEP e impressão no CRM; não representa integração externa real.
- O escopo singleton de um bean Spring é gerenciado pelo contêiner e não deve ser confundido automaticamente com uma implementação GoF baseada em construtor privado.

## Skill para agentes de IA

O arquivo [SKILL.md](SKILL.md) define o fluxo de trabalho do **Java Design Pattern Architect**.

A habilidade orienta o agente a:

1. Contextualizar requisitos e restrições.
2. Diagnosticar o problema antes de escolher um padrão.
3. Recomendar uma opção principal e alternativas.
4. Explicar benefícios, custos e condições de uso.
5. Produzir código Java coerente com o contexto.
6. Definir testes e critérios de aceitação.
7. Revisar acoplamento, concorrência, ciclo de vida e complexidade.

Referências complementares:

- [Catálogo de padrões](references/pattern-catalog.md)
- [Framework de decisão](references/decision-framework.md)
- [Cenários de exemplo](examples/scenarios.json)

## Estrutura

```text
.
├── SKILL.md
├── README.md
├── references/
│   ├── decision-framework.md
│   └── pattern-catalog.md
├── tools/
│   ├── __init__.py
│   └── pattern_advisor.py
├── tests/
│   └── test_pattern_advisor.py
├── examples/
│   └── scenarios.json
├── src/
│   └── one/digitalinnovation/gof/
└── requirements.txt
```

## Validação

Os testes automatizados verificam recomendações de Strategy, Facade e Singleton, cenário inconclusivo e rejeição de entrada vazia.

O workflow de integração contínua executa a suíte com Python 3.10 e 3.12 a cada Pull Request e atualização da branch principal.

## Limites de utilização

- A triagem é heurística e baseada em palavras-chave.
- Uma correspondência textual não comprova que o padrão seja a melhor solução.
- A análise de código real exige acesso ao código e ao contexto de execução.
- Os exemplos Java originais são didáticos e devem ser avaliados antes de uso em produção.
- A habilidade não declara conformidade, segurança ou desempenho sem evidências.

## Créditos e origem

Este repositório é um fork do laboratório [digitalinnovationone/lab-padroes-projeto-java](https://github.com/digitalinnovationone/lab-padroes-projeto-java). As implementações Java originais foram mantidas como base didática; a habilidade, o mecanismo de triagem, os testes, as referências e a documentação operacional foram adicionados neste fork. Os créditos existentes nos arquivos-fonte foram preservados.

## Autor

**Rafael Ornelas Tozato**  
Qualidade Industrial • Governança 4.0 • Engenharia Química • Dados • Automação

[GitHub](https://github.com/Rafael-TOZATO) · [LinkedIn](https://www.linkedin.com/in/rafaeltozato81) · [Agensi](https://www.agensi.io/creators/rafael-ornelas-tozato) · [Professional Technical Hub](https://rafael-tozato-hub.vercel.app/)

---

<div align="center">

**Java Design Pattern Architect**  
Decisões de projeto fundamentadas. Código mais claro. Arquitetura consciente.

</div>
