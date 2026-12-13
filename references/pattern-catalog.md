# Catálogo de padrões e contexto Java

## Padrões presentes no laboratório original

### Singleton
O projeto demonstra três implementações: inicialização lazy, eager e lazy holder. A versão lazy simples não protege a criação concorrente. Lazy holder utiliza inicialização de classe para obter inicialização sob demanda com garantias de segurança de inicialização da JVM. Em aplicações Spring, o escopo singleton do contêiner não é automaticamente equivalente a um Singleton GoF implementado com construtor privado.

### Strategy
O laboratório define a interface `Comportamento`, implementações concretas e um contexto `Robo` que delega a execução. O padrão permite trocar o comportamento sem alterar o contexto.

### Facade
A classe `Facade` coordena os subsistemas de CRM e CEP e oferece ao cliente uma operação simplificada. No exemplo, o CEP retorna dados fixos e o CRM imprime os dados; não existe integração externa real.

## Padrões adicionais para análise

- **Factory:** encapsula a seleção e criação de implementações.
- **Builder:** organiza a construção de objetos com múltiplas opções.
- **Adapter:** traduz um contrato para outro.
- **Observer:** publica mudanças para assinantes.
- **Decorator:** compõe responsabilidades adicionais em torno de um objeto.

A recomendação deve ser baseada no problema e nos pontos de mudança, não na quantidade de padrões utilizados.
