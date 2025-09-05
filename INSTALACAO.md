# Instruções de Instalação e Execução

## Pré-requisitos

### 1. Instalação do Python

**Windows:**
1. Acesse [python.org](https://www.python.org/downloads/)
2. Baixe a versão mais recente do Python 3.x
3. Durante a instalação, **marque a opção "Add Python to PATH"**
4. Verifique a instalação executando no terminal:
   ```cmd
   python --version
   ```

**Linux/Mac:**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip

# macOS (com Homebrew)
brew install python3

# Verificar instalação
python3 --version
```

### 2. Verificação dos Arquivos

Certifique-se de que todos os arquivos estão no mesmo diretório:
- `base_conhecimento.py`
- `sistema_especialista.py`
- `regras_diagnostico.py`
- `main.py`
- `demo_simples.py`

## Execução do Sistema

### Opção 1: Demonstração Simples
```bash
python demo_simples.py
```

### Opção 2: Execução Completa
```bash
python main.py
```

### Opção 3: Execução com Python3 (Linux/Mac)
```bash
python3 demo_simples.py
python3 main.py
```

## Solução de Problemas

### Erro: "Python não foi encontrado"
**Solução:**
1. Reinstale o Python marcando "Add Python to PATH"
2. Ou adicione manualmente o Python ao PATH do sistema
3. Reinicie o terminal após a instalação

### Erro: "ModuleNotFoundError"
**Solução:**
1. Certifique-se de que todos os arquivos estão no mesmo diretório
2. Execute o comando a partir do diretório correto

### Erro de Codificação (Windows)
**Solução:**
1. Execute no PowerShell ou CMD
2. Ou adicione ao início dos arquivos Python:
   ```python
   # -*- coding: utf-8 -*-
   ```

## Testando a Instalação

Execute este comando simples para testar:
```python
python -c "print('Python está funcionando!')"
```

Se aparecer "Python está funcionando!", a instalação está correta.

## Estrutura de Arquivos Esperada

```
seu_diretorio/
├── base_conhecimento.py
├── sistema_especialista.py
├── regras_diagnostico.py
├── main.py
├── demo_simples.py
├── README.md
├── INSTALACAO.md
├── requirements.txt
└── exemplo_saida.txt
```

## Próximos Passos

1. Execute `python demo_simples.py` para ver uma demonstração básica
2. Execute `python main.py` para ver todos os casos de teste
3. Explore o código para entender como funciona
4. Experimente adicionar novas regras ou sintomas

## Suporte

Se encontrar problemas:
1. Verifique se o Python está instalado corretamente
2. Confirme que todos os arquivos estão presentes
3. Execute a partir do diretório correto
4. Consulte o arquivo `exemplo_saida.txt` para ver a saída esperada
