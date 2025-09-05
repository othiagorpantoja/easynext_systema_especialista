# Sistema Especialista para Diagnóstico de Condições Respiratórias

Este projeto implementa um sistema especialista que utiliza lógica proposicional para auxiliar no diagnóstico de condições respiratórias baseado em sintomas relatados por pacientes.

## Características do Sistema

### 🧠 Base de Conhecimento
- **Fatos**: Armazena sintomas e informações fornecidas pelo paciente
- **Regras**: Define relações lógicas entre sintomas e diagnósticos possíveis
- **Inferência**: Aplica regras sequencialmente para deduzir conclusões

### 🔍 Mecanismo de Inferência
- Utiliza lógica proposicional para raciocínio
- Aplica regras de forma iterativa até não conseguir mais inferências
- Mantém histórico completo do processo de raciocínio
- Fornece explicações detalhadas do diagnóstico

### 🏥 Diagnósticos Suportados
- **Pneumonia** (simples e grave)
- **Bronquite** (infecciosa)
- **Asma** e crise asmática
- **Infecções respiratórias**
- **Resfriado comum**
- **Gripe**
- **Pneumonia bacteriana**

## Estrutura do Projeto

```
├── base_conhecimento.py      # Classe para gerenciar fatos e regras
├── sistema_especialista.py   # Mecanismo de inferência principal
├── regras_diagnostico.py     # Regras específicas de diagnóstico
├── main.py                   # Demonstrações e testes
└── README.md                 # Documentação
```

## Como Usar

### Execução Básica
```bash
python main.py
```

### Exemplo de Uso Programático
```python
from base_conhecimento import BaseDeConhecimento
from sistema_especialista import SistemaEspecialista
from regras_diagnostico import configurar_regras_respiratorias

# Criar e configurar o sistema
base = BaseDeConhecimento()
configurar_regras_respiratorias(base)
sistema = SistemaEspecialista(base)

# Adicionar sintomas do paciente
sintomas = ["febre_alta", "tosse", "dificuldade_respirar"]
sistema.adicionar_sintomas(sintomas)

# Inferir diagnósticos
diagnosticos = sistema.inferir_diagnosticos()

# Ver resultado completo
sistema.exibir_resultado_completo()
```

## Sintomas Disponíveis

### Sintomas de Febre
- `febre_alta`
- `febre_baixa`
- `febre_muito_alta`
- `febre_persistente`

### Sintomas de Tosse
- `tosse`
- `tosse_seca`
- `tosse_produtiva`
- `tosse_persistente`

### Sintomas Respiratórios
- `dificuldade_respirar`
- `dificuldade_respirar_severa`
- `chiado_no_peito`

### Outros Sintomas
- `dor_no_peito`
- `dor_de_garganta`
- `dor_de_cabeça`
- `calafrios`
- `coriza`
- `confusão_mental`

## Exemplos de Regras

O sistema utiliza regras como:

```
SE febre_alta E tosse ENTÃO infecção_respiratória
SE infecção_respiratória E dificuldade_respirar ENTÃO pneumonia
SE pneumonia E febre_muito_alta ENTÃO pneumonia_grave
```

## Casos de Teste Incluídos

1. **Caso 1**: Pneumonia (febre_alta + tosse + dificuldade_respirar)
2. **Caso 2**: Bronquite (febre_alta + tosse + dor_no_peito)
3. **Caso 3**: Asma (dificuldade_respirar + chiado_no_peito + tosse_persistente)
4. **Caso 4**: Pneumonia bacteriana (febre_alta + calafrios + tosse_produtiva)
5. **Caso 5**: Resfriado comum (tosse_seca + dor_de_garganta + coriza)
6. **Caso 6**: Caso complexo com múltiplas inferências

## Funcionalidades

### ✅ Implementadas
- [x] Base de conhecimento com fatos e regras
- [x] Mecanismo de inferência com lógica proposicional
- [x] Sistema de explicação do raciocínio
- [x] Múltiplos casos de teste
- [x] Interface interativa
- [x] Histórico de inferências
- [x] Recomendações médicas

### 🔧 Características Técnicas
- **Linguagem**: Python 3.x
- **Paradigma**: Programação Orientada a Objetos
- **Lógica**: Proposicional com inferência forward-chaining
- **Estrutura**: Modular e extensível

## Limitações e Considerações

⚠️ **IMPORTANTE**: Este é um sistema educacional e de demonstração. Não deve ser usado para diagnósticos médicos reais. Sempre consulte profissionais médicos qualificados.

### Limitações
- Não substitui avaliação médica profissional
- Baseado em regras simples e limitadas
- Não considera histórico médico do paciente
- Não inclui exames laboratoriais ou de imagem

## Extensibilidade

O sistema foi projetado para ser facilmente extensível:

1. **Novas regras**: Adicione regras em `regras_diagnostico.py`
2. **Novos sintomas**: Inclua sintomas na lista de sintomas disponíveis
3. **Novos diagnósticos**: Crie regras para novos diagnósticos
4. **Interface**: Modifique `main.py` para diferentes interfaces

## Contribuição

Para contribuir com o projeto:
1. Adicione novas regras de diagnóstico
2. Implemente novos casos de teste
3. Melhore a interface do usuário
4. Adicione validações e tratamento de erros

## Licença

Este projeto é para fins educacionais e de demonstração.
