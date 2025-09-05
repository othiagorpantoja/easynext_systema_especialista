# Arquitetura do Sistema Especialista

## Visão Geral

O sistema especialista para diagnóstico respiratório segue uma arquitetura baseada em conhecimento com os seguintes componentes principais:

```
┌─────────────────────────────────────────────────────────────┐
│                    SISTEMA ESPECIALISTA                     │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────────────────────┐ │
│  │ Base de         │    │ Sistema Especialista            │ │
│  │ Conhecimento    │◄──►│ (Mecanismo de Inferência)      │ │
│  │                 │    │                                 │ │
│  │ • Fatos         │    │ • Forward Chaining             │ │
│  │ • Regras        │    │ • Explicação do Raciocínio     │ │
│  │ • Sintomas      │    │ • Histórico de Inferências     │ │
│  └─────────────────┘    └─────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ Interface do    │
                    │ Usuário         │
                    │                 │
                    │ • Casos de Teste│
                    │ • Interface     │
                    │   Interativa    │
                    └─────────────────┘
```

## Componentes Detalhados

### 1. Base de Conhecimento (`BaseDeConhecimento`)

**Responsabilidades:**
- Armazenar fatos (sintomas do paciente)
- Gerenciar regras de inferência
- Validar e organizar informações

**Estrutura:**
```python
class BaseDeConhecimento:
    def __init__(self):
        self.fatos = []      # Lista de sintomas conhecidos
        self.regras = []     # Lista de regras de diagnóstico
```

**Métodos principais:**
- `adicionar_fato(fato)` - Adiciona sintoma
- `adicionar_regra(antecedentes, consequente)` - Adiciona regra
- `verificar_fato(fato)` - Verifica se fato existe
- `exibir_base_conhecimento()` - Mostra toda a base

### 2. Sistema Especialista (`SistemaEspecialista`)

**Responsabilidades:**
- Executar processo de inferência
- Aplicar regras sequencialmente
- Gerar explicações do raciocínio
- Fornecer diagnósticos finais

**Estrutura:**
```python
class SistemaEspecialista:
    def __init__(self, base_conhecimento):
        self.base_conhecimento = base_conhecimento
        self.historico_inferencia = []
        self.diagnosticos = []
```

**Métodos principais:**
- `adicionar_sintomas(sintomas)` - Adiciona sintomas do paciente
- `inferir_diagnosticos()` - Executa inferência
- `explicar_raciocinio()` - Gera explicação
- `exibir_resultado_completo()` - Mostra resultado final

### 3. Regras de Diagnóstico (`regras_diagnostico.py`)

**Responsabilidades:**
- Definir regras específicas para diagnóstico respiratório
- Configurar base de conhecimento inicial
- Fornecer lista de sintomas disponíveis

**Exemplos de regras:**
```
SE febre_alta E tosse ENTÃO infecção_respiratória
SE infecção_respiratória E dificuldade_respirar ENTÃO pneumonia
SE pneumonia E febre_muito_alta ENTÃO pneumonia_grave
```

## Fluxo de Execução

### 1. Inicialização
```
1. Criar BaseDeConhecimento
2. Configurar regras (configurar_regras_respiratorias)
3. Criar SistemaEspecialista
```

### 2. Entrada de Dados
```
1. Paciente relata sintomas
2. Sintomas são adicionados como fatos
3. Base de conhecimento é atualizada
```

### 3. Processo de Inferência
```
1. Verificar regras aplicáveis
2. Aplicar regras que têm antecedentes satisfeitos
3. Adicionar consequentes como novos fatos
4. Repetir até não haver mais inferências
5. Registrar histórico de cada passo
```

### 4. Saída de Resultados
```
1. Listar diagnósticos encontrados
2. Explicar raciocínio seguido
3. Fornecer recomendações médicas
```

## Algoritmo de Inferência

### Forward Chaining (Encadeamento para Frente)

```python
def inferir_diagnosticos(self):
    novas_inferencias = True
    iteracao = 0
    
    while novas_inferencias:
        iteracao += 1
        novas_inferencias = False
        
        for regra in self.regras:
            # Verificar se antecedentes estão presentes
            if todos_antecedentes_presentes(regra):
                # Verificar se consequente ainda não foi inferido
                if consequente_nao_presente(regra):
                    # Aplicar regra
                    adicionar_consequente(regra)
                    registrar_inferencia(regra)
                    novas_inferencias = True
                    break  # Aplicar uma regra por vez
```

## Estrutura de Dados

### Fato
```python
fato = "febre_alta"  # String simples
```

### Regra
```python
regra = {
    'antecedentes': ["febre_alta", "tosse"],
    'consequente': "infecção_respiratória",
    'explicacao': "Febre alta combinada com tosse indica infecção respiratória"
}
```

### Inferência
```python
inferencia = {
    'iteracao': 1,
    'regra': regra,
    'consequente': "infecção_respiratória"
}
```

## Casos de Uso

### 1. Diagnóstico Simples
**Entrada:** `["febre_alta", "tosse"]`
**Processo:** 
1. Aplica regra: `febre_alta + tosse → infecção_respiratória`
**Saída:** `["infecção_respiratória"]`

### 2. Diagnóstico Complexo
**Entrada:** `["febre_alta", "tosse", "dificuldade_respirar"]`
**Processo:**
1. Aplica regra: `febre_alta + tosse → infecção_respiratória`
2. Aplica regra: `infecção_respiratória + dificuldade_respirar → pneumonia`
**Saída:** `["infecção_respiratória", "pneumonia"]`

## Extensibilidade

### Adicionando Novas Regras
```python
base_conhecimento.adicionar_regra(
    ["novo_sintoma1", "novo_sintoma2"],
    "novo_diagnostico",
    "Explicação da nova regra"
)
```

### Adicionando Novos Sintomas
```python
sintomas_disponiveis.append("novo_sintoma")
```

### Modificando Interface
- Editar `main.py` para novas funcionalidades
- Adicionar novos casos de teste
- Implementar interface gráfica

## Vantagens da Arquitetura

1. **Modularidade**: Componentes bem separados
2. **Extensibilidade**: Fácil adição de regras e sintomas
3. **Transparência**: Explicação completa do raciocínio
4. **Manutenibilidade**: Código organizado e documentado
5. **Testabilidade**: Casos de teste abrangentes
