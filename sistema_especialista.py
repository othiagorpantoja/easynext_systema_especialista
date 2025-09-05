"""
Sistema Especialista para Diagnóstico de Condições Respiratórias
Sistema Especialista - Mecanismo de inferência e raciocínio
"""

from base_conhecimento import BaseDeConhecimento

class SistemaEspecialista:
    """
    Classe principal do sistema especialista que implementa o mecanismo de inferência.
    Utiliza lógica proposicional para deduzir diagnósticos baseados em fatos e regras.
    """
    
    def __init__(self, base_conhecimento=None):
        """
        Inicializa o sistema especialista.
        
        Args:
            base_conhecimento (BaseDeConhecimento): Base de conhecimento a ser utilizada
        """
        if base_conhecimento is None:
            self.base_conhecimento = BaseDeConhecimento()
        else:
            self.base_conhecimento = base_conhecimento
        
        self.historico_inferencia = []  # Armazena o histórico de inferências
        self.diagnosticos = []  # Armazena os diagnósticos encontrados
    
    def adicionar_sintomas(self, sintomas):
        """
        Adiciona sintomas (fatos) do paciente à base de conhecimento.
        
        Args:
            sintomas (list): Lista de sintomas relatados pelo paciente
        """
        print(f"\nAdicionando sintomas do paciente: {', '.join(sintomas)}")
        for sintoma in sintomas:
            self.base_conhecimento.adicionar_fato(sintoma)
    
    def inferir_diagnosticos(self):
        """
        Executa o processo de inferência para deduzir diagnósticos.
        Aplica as regras sequencialmente até não conseguir mais inferências.
        
        Returns:
            list: Lista de diagnósticos encontrados
        """
        print("\n" + "="*60)
        print("INICIANDO PROCESSO DE INFERÊNCIA")
        print("="*60)
        
        self.diagnosticos = []
        self.historico_inferencia = []
        iteracao = 0
        novas_inferencias = True
        
        while novas_inferencias:
            iteracao += 1
            novas_inferencias = False
            
            print(f"\n--- Iteração {iteracao} ---")
            print(f"Fatos atuais: {', '.join(self.base_conhecimento.obter_fatos())}")
            
            for regra in self.base_conhecimento.obter_regras():
                # Verifica se todos os antecedentes da regra estão presentes
                antecedentes_presentes = all(
                    self.base_conhecimento.verificar_fato(antecedente) 
                    for antecedente in regra['antecedentes']
                )
                
                # Verifica se o consequente ainda não foi inferido
                consequente_nao_presente = not self.base_conhecimento.verificar_fato(regra['consequente'])
                
                if antecedentes_presentes and consequente_nao_presente:
                    # Aplica a regra
                    self.base_conhecimento.adicionar_fato(regra['consequente'])
                    self.diagnosticos.append(regra['consequente'])
                    novas_inferencias = True
                    
                    # Registra a inferência no histórico
                    inferencia = {
                        'iteracao': iteracao,
                        'regra': regra,
                        'consequente': regra['consequente']
                    }
                    self.historico_inferencia.append(inferencia)
                    
                    print(f"✓ Regra aplicada: SE {' E '.join(regra['antecedentes'])} ENTÃO {regra['consequente']}")
                    break  # Aplica uma regra por vez e recomeça
        
        print(f"\nProcesso de inferência concluído em {iteracao} iterações.")
        return self.diagnosticos
    
    def obter_diagnosticos(self):
        """
        Retorna os diagnósticos encontrados.
        
        Returns:
            list: Lista de diagnósticos
        """
        return self.diagnosticos.copy()
    
    def explicar_raciocinio(self):
        """
        Explica o raciocínio seguido para chegar aos diagnósticos.
        
        Returns:
            str: Explicação detalhada do processo de inferência
        """
        if not self.historico_inferencia:
            return "Nenhuma inferência foi realizada ainda."
        
        explicacao = "\n" + "="*60 + "\n"
        explicacao += "EXPLICAÇÃO DO RACIOCÍNIO\n"
        explicacao += "="*60 + "\n"
        
        explicacao += f"Sintomas iniciais: {', '.join(self.base_conhecimento.obter_fatos()[:len(self.base_conhecimento.obter_fatos())-len(self.diagnosticos)])}\n\n"
        
        for inferencia in self.historico_inferencia:
            regra = inferencia['regra']
            explicacao += f"Passo {inferencia['iteracao']}:\n"
            explicacao += f"  • Observamos: {', '.join(regra['antecedentes'])}\n"
            explicacao += f"  • Aplicamos a regra: SE {' E '.join(regra['antecedentes'])} ENTÃO {regra['consequente']}\n"
            if regra['explicacao']:
                explicacao += f"  • Explicação: {regra['explicacao']}\n"
            explicacao += f"  • Conclusão: {regra['consequente']}\n\n"
        
        explicacao += f"DIAGNÓSTICOS FINAIS: {', '.join(self.diagnosticos)}\n"
        explicacao += "="*60
        
        return explicacao
    
    def exibir_resultado_completo(self):
        """Exibe o resultado completo do diagnóstico com explicação."""
        print(self.explicar_raciocinio())
        
        print("\n" + "="*60)
        print("RESUMO DO DIAGNÓSTICO")
        print("="*60)
        print(f"Sintomas relatados: {', '.join(self.base_conhecimento.obter_fatos()[:len(self.base_conhecimento.obter_fatos())-len(self.diagnosticos)])}")
        print(f"Diagnósticos encontrados: {', '.join(self.diagnosticos) if self.diagnosticos else 'Nenhum diagnóstico específico'}")
        
        if self.diagnosticos:
            print("\nRecomendações:")
            for diagnostico in self.diagnosticos:
                if "pneumonia" in diagnostico.lower():
                    print("  • Pneumonia: Consulte um médico imediatamente. Pode ser necessário tratamento com antibióticos.")
                elif "infecção respiratória" in diagnostico.lower():
                    print("  • Infecção respiratória: Repouso, hidratação e acompanhamento médico.")
                elif "bronquite" in diagnostico.lower():
                    print("  • Bronquite: Evite irritantes, mantenha-se hidratado e consulte um médico.")
        
        print("="*60)
    
    def reiniciar_sistema(self):
        """Reinicia o sistema, limpando fatos e histórico."""
        self.base_conhecimento.limpar_fatos()
        self.diagnosticos = []
        self.historico_inferencia = []
        print("Sistema reiniciado. Pronto para novo diagnóstico.")
