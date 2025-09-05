"""
Sistema Especialista para Diagnóstico de Condições Respiratórias
Base de Conhecimento - Gerencia fatos e regras do sistema
"""

class BaseDeConhecimento:
    """
    Classe responsável por gerenciar a base de conhecimento do sistema especialista.
    Armazena fatos (sintomas) e regras (relações lógicas para diagnóstico).
    """
    
    def __init__(self):
        """Inicializa a base de conhecimento com listas vazias de fatos e regras."""
        self.fatos = []  # Lista de fatos conhecidos
        self.regras = []  # Lista de regras de inferência
        
    def adicionar_fato(self, fato):
        """
        Adiciona um novo fato à base de conhecimento.
        
        Args:
            fato (str): O fato a ser adicionado (ex: "febre_alta", "tosse")
        """
        if fato not in self.fatos:
            self.fatos.append(fato)
            print(f"Fato adicionado: {fato}")
    
    def adicionar_regra(self, antecedentes, consequente, explicacao=""):
        """
        Adiciona uma nova regra à base de conhecimento.
        
        Args:
            antecedentes (list): Lista de condições que devem ser verdadeiras
            consequente (str): O resultado/conclusão da regra
            explicacao (str): Explicação da regra para fins de documentação
        """
        regra = {
            'antecedentes': antecedentes,
            'consequente': consequente,
            'explicacao': explicacao
        }
        self.regras.append(regra)
        print(f"Regra adicionada: SE {' E '.join(antecedentes)} ENTÃO {consequente}")
    
    def verificar_fato(self, fato):
        """
        Verifica se um fato está presente na base de conhecimento.
        
        Args:
            fato (str): O fato a ser verificado
            
        Returns:
            bool: True se o fato existe, False caso contrário
        """
        return fato in self.fatos
    
    def obter_fatos(self):
        """
        Retorna todos os fatos conhecidos.
        
        Returns:
            list: Lista de todos os fatos
        """
        return self.fatos.copy()
    
    def obter_regras(self):
        """
        Retorna todas as regras da base de conhecimento.
        
        Returns:
            list: Lista de todas as regras
        """
        return self.regras.copy()
    
    def limpar_fatos(self):
        """Remove todos os fatos da base de conhecimento."""
        self.fatos.clear()
        print("Todos os fatos foram removidos da base de conhecimento.")
    
    def exibir_base_conhecimento(self):
        """Exibe toda a base de conhecimento de forma organizada."""
        print("\n" + "="*50)
        print("BASE DE CONHECIMENTO")
        print("="*50)
        
        print("\nFATOS CONHECIDOS:")
        if self.fatos:
            for i, fato in enumerate(self.fatos, 1):
                print(f"  {i}. {fato}")
        else:
            print("  Nenhum fato conhecido.")
        
        print("\nREGRAS DE INFERÊNCIA:")
        if self.regras:
            for i, regra in enumerate(self.regras, 1):
                antecedentes = " E ".join(regra['antecedentes'])
                print(f"  {i}. SE {antecedentes} ENTÃO {regra['consequente']}")
                if regra['explicacao']:
                    print(f"     Explicação: {regra['explicacao']}")
        else:
            print("  Nenhuma regra definida.")
        
        print("="*50)
