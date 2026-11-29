<div align="center">

![Explorando Padrões de Projeto na Prática com Java](./padroes-de-projeto-java-animado.gif)

</div>

# ☕ Explorando Padrões de Projeto na Prática com Java

<p align="center">
  <img src="https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white" alt="Java">
  <img src="https://img.shields.io/badge/Eclipse-2C2255?style=for-the-badge&logo=eclipse&logoColor=white" alt="Eclipse">
  <img src="https://img.shields.io/badge/Build-Pure_Java-007396?style=for-the-badge&logo=java&logoColor=white" alt="Build Pure Java">
  <img src="https://img.shields.io/badge/License-MIT-2563EB?style=for-the-badge" alt="Licença MIT">
  <a href="https://github.com/Rafael-TOZATO/lab-padroes-projeto-java">
    <img src="https://img.shields.io/badge/CodeQL-Passed-16A34A?style=for-the-badge&logo=githubactions&logoColor=white" alt="CodeQL Passed">
  </a>
</p>

<p align="center">
  <b>Rafael Ornelas Tozato</b><br>
  Engenharia Química | Garantia da Qualidade | Governança 4.0
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/rafaeltozato81">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn">
  </a>
  <a href="https://medium.com/@ornelas.tozato">
    <img src="https://img.shields.io/badge/Medium-000000?style=for-the-badge&logo=medium&logoColor=white" alt="Medium">
  </a>
  <a href="https://www.agensi.io/creators/rafael-ornelas-tozato">
    <img src="https://img.shields.io/badge/Agensi.io-6D28D9?style=for-the-badge" alt="Agensi.io">
  </a>
  <a href="https://dev.to/rafaeltozato">
    <img src="https://img.shields.io/badge/DEV-0A0A0A?style=for-the-badge&logo=devdotto&logoColor=white" alt="DEV Community">
  </a>
</p>

## 📌 Sobre o Projeto

Este repositório contém as implementações práticas dos **Padrões de Projeto (Design Patterns)** da GoF (Gang of Four) desenvolvidos em **Java Puro**, sem dependência de frameworks externos.

O foco deste laboratório é compreender a estrutura fundamental, a orientação a objetos e a aplicação direta dos conceitos de arquitetura limpa em nível de código.

## 🏛️ Padrões de Projeto Implementados

| Padrão | Categoria | Descrição / Aplicação |
| :--- | :--- | :--- |
| 🧩 **Singleton** | Criacional | Garante a existência de apenas uma instância de uma classe, mantendo um ponto global de acesso. |
| 🎯 **Strategy** | Comportamental | Define uma família de algoritmos, encapsulando cada um deles e os torna intercambiáveis em tempo de execução. |
| 🏛️ **Facade** | Estrutural | Prove uma interface simplificada e unificada para um conjunto complexo de subsistemas (ex: CRM e CEP). |

## 🛠️ Tecno-Stack e Requisitos

- **Linguagem:** Java 17+ / OpenJDK
- **IDE Recomendada:** Eclipse / VS Code / IntelliJ IDEA
- **Paradigma:** Orientação a Objetos (POO) com Design Patterns GoF

## 📂 Estrutura de Pastas do Projeto

```text
src/
├── One/DigitalInnovation/gof/
│   ├── singleton/        # Implementações do Padrão Singleton
│   ├── strategy/         # Implementações do Padrão Strategy
│   └── facade/           # Implementação da Fachada Unificada
├── Subsistema1/CRM/       # Subsistema encapsulado de CRM
└── subsistema2/cep/       # Subsistema encapsulado de CEP
