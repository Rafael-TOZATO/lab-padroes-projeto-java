# Framework de decisão arquitetural

## Perguntas de diagnóstico

1. O que varia e com que frequência?
2. Quem decide qual implementação será utilizada?
3. Há vários subsistemas que o cliente precisa coordenar?
4. Existe uma exigência comprovada de instância única?
5. O objeto possui muitos parâmetros opcionais ou etapas de construção?
6. Há uma interface legada ou externa incompatível?
7. Um evento precisa notificar múltiplos consumidores?
8. É necessário combinar responsabilidades sem multiplicar subclasses?

## Critérios de avaliação

Avalie cada alternativa de 1 a 5, justificando cada nota:

- Adequação ao problema.
- Redução de acoplamento.
- Coesão e clareza.
- Testabilidade.
- Custo de implementação.
- Custo de manutenção.
- Compatibilidade com o contexto Java e framework.

Não some notas mecanicamente para substituir julgamento técnico. Uma solução mais simples deve vencer quando atender aos requisitos.

## Validação

- Defina comportamento esperado e critérios de aceitação.
- Cubra caminhos normais, limites e falhas.
- Verifique concorrência quando houver estado compartilhado.
- Teste a substituição de estratégias e implementações.
- Confirme que abstrações não escondem erros ou efeitos colaterais.
- Registre premissas e limitações.
