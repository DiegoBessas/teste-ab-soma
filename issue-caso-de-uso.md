## Caso de uso: Executar teste A/B de soma

### Objetivo
Permitir que o estudante execute um teste A/B para comparar duas implementações de soma:
- soma recursiva
- soma iterativa

### Atores
- Estudante

### Pré-condições
- O programa deve estar disponível para execução
- O ambiente deve suportar Python
- A massa de dados deve ser gerada automaticamente

### Pós-condições
- O sistema exibe os resultados das duas versões
- O sistema mostra os tempos medidos
- O sistema apresenta uma tabela comparativa

## Diagrama de Caso de Uso
![Diagrama de Caso de Uso](docs/imagens/diagrama-teste-ab-soma.png)

### Fluxo principal
1. O estudante executa o programa.
2. O sistema gera uma lista aleatória de números.
3. O sistema executa a soma recursiva sobre a lista.
4. O sistema registra o resultado e o tempo da execução recursiva.
5. O sistema executa a soma iterativa sobre a mesma lista.
6. O sistema registra o resultado e o tempo da execução iterativa.
7. O sistema repete o processo pelo número definido de execuções.
8. O sistema monta uma tabela comparativa.
9. O sistema exibe o tempo médio de cada abordagem.
10. O estudante analisa os resultados.

### Fluxo alternativo

#### A1. Exibir resumo final
1. Após montar a tabela, o sistema exibe um resumo com:
   - tempo médio da versão recursiva
   - tempo médio da versão iterativa
   - indicação da versão mais rápida

### Fluxo de exceção

#### E1. Erro por limite de recursão
1. Durante a execução da soma recursiva, a profundidade máxima de recursão é atingida.
2. O sistema informa que a massa de dados excede o limite suportado.
3. O teste é encerrado ou reiniciado com massa menor.

#### E2. Erro de execução
1. O sistema encontra uma falha inesperada durante o teste.
2. O sistema informa que não foi possível concluir a comparação.
3. O caso de uso é encerrado.

## Regras de negócio
- As duas versões devem usar exatamente a mesma massa de dados em cada execução
- Os resultados das somas devem ser iguais para a comparação ser válida
- A comparação principal deve usar o tempo de execução
- O teste deve ser repetido várias vezes
