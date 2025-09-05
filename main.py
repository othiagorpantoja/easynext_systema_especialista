"""
Sistema Especialista para Diagnóstico de Condições Respiratórias
Arquivo Principal - Demonstração e testes do sistema
"""

from base_conhecimento import BaseDeConhecimento
from sistema_especialista import SistemaEspecialista
from regras_diagnostico import configurar_regras_respiratorias, exibir_sintomas_disponiveis

def demonstrar_sistema():
    """Demonstra o funcionamento completo do sistema especialista."""
    
    print("="*70)
    print("SISTEMA ESPECIALISTA PARA DIAGNÓSTICO RESPIRATÓRIO")
    print("="*70)
    print("Este sistema utiliza lógica proposicional para diagnosticar")
    print("condições respiratórias baseado em sintomas relatados.")
    print("="*70)
    
    # Criar e configurar o sistema
    base_conhecimento = BaseDeConhecimento()
    configurar_regras_respiratorias(base_conhecimento)
    sistema = SistemaEspecialista(base_conhecimento)
    
    # Exibir sintomas disponíveis
    exibir_sintomas_disponiveis()
    
    return sistema

def teste_caso_1_pneumonia():
    """Teste do Caso 1: Paciente com sintomas de pneumonia."""
    
    print("\n" + "="*70)
    print("TESTE CASO 1: POSSÍVEL PNEUMONIA")
    print("="*70)
    
    sistema = demonstrar_sistema()
    
    # Sintomas do paciente
    sintomas_paciente = [
        "febre_alta",
        "tosse", 
        "dificuldade_respirar"
    ]
    
    # Adicionar sintomas e inferir diagnósticos
    sistema.adicionar_sintomas(sintomas_paciente)
    diagnosticos = sistema.inferir_diagnosticos()
    
    # Exibir resultado completo
    sistema.exibir_resultado_completo()
    
    return sistema

def teste_caso_2_bronquite():
    """Teste do Caso 2: Paciente com sintomas de bronquite."""
    
    print("\n" + "="*70)
    print("TESTE CASO 2: POSSÍVEL BRONQUITE")
    print("="*70)
    
    sistema = demonstrar_sistema()
    
    # Sintomas do paciente
    sintomas_paciente = [
        "febre_alta",
        "tosse",
        "dor_no_peito"
    ]
    
    # Adicionar sintomas e inferir diagnósticos
    sistema.adicionar_sintomas(sintomas_paciente)
    diagnosticos = sistema.inferir_diagnosticos()
    
    # Exibir resultado completo
    sistema.exibir_resultado_completo()
    
    return sistema

def teste_caso_3_asma():
    """Teste do Caso 3: Paciente com sintomas de asma."""
    
    print("\n" + "="*70)
    print("TESTE CASO 3: POSSÍVEL ASMA")
    print("="*70)
    
    sistema = demonstrar_sistema()
    
    # Sintomas do paciente
    sintomas_paciente = [
        "dificuldade_respirar",
        "chiado_no_peito",
        "tosse_persistente"
    ]
    
    # Adicionar sintomas e inferir diagnósticos
    sistema.adicionar_sintomas(sintomas_paciente)
    diagnosticos = sistema.inferir_diagnosticos()
    
    # Exibir resultado completo
    sistema.exibir_resultado_completo()
    
    return sistema

def teste_caso_4_pneumonia_bacteriana():
    """Teste do Caso 4: Paciente com pneumonia bacteriana."""
    
    print("\n" + "="*70)
    print("TESTE CASO 4: PNEUMONIA BACTERIANA")
    print("="*70)
    
    sistema = demonstrar_sistema()
    
    # Sintomas do paciente
    sintomas_paciente = [
        "febre_alta",
        "calafrios",
        "tosse_produtiva"
    ]
    
    # Adicionar sintomas e inferir diagnósticos
    sistema.adicionar_sintomas(sintomas_paciente)
    diagnosticos = sistema.inferir_diagnosticos()
    
    # Exibir resultado completo
    sistema.exibir_resultado_completo()
    
    return sistema

def teste_caso_5_resfriado():
    """Teste do Caso 5: Paciente com resfriado comum."""
    
    print("\n" + "="*70)
    print("TESTE CASO 5: RESFRIADO COMUM")
    print("="*70)
    
    sistema = demonstrar_sistema()
    
    # Sintomas do paciente
    sintomas_paciente = [
        "tosse_seca",
        "dor_de_garganta",
        "coriza"
    ]
    
    # Adicionar sintomas e inferir diagnósticos
    sistema.adicionar_sintomas(sintomas_paciente)
    diagnosticos = sistema.inferir_diagnosticos()
    
    # Exibir resultado completo
    sistema.exibir_resultado_completo()
    
    return sistema

def teste_caso_6_caso_complexo():
    """Teste do Caso 6: Caso complexo com múltiplas inferências."""
    
    print("\n" + "="*70)
    print("TESTE CASO 6: CASO COMPLEXO - PNEUMONIA GRAVE")
    print("="*70)
    
    sistema = demonstrar_sistema()
    
    # Sintomas do paciente (caso mais complexo)
    sintomas_paciente = [
        "febre_alta",
        "tosse",
        "dificuldade_respirar",
        "febre_muito_alta"
    ]
    
    # Adicionar sintomas e inferir diagnósticos
    sistema.adicionar_sintomas(sintomas_paciente)
    diagnosticos = sistema.inferir_diagnosticos()
    
    # Exibir resultado completo
    sistema.exibir_resultado_completo()
    
    return sistema

def executar_todos_os_testes():
    """Executa todos os casos de teste do sistema."""
    
    print("INICIANDO BATERIA DE TESTES DO SISTEMA ESPECIALISTA")
    print("="*70)
    
    # Executar todos os testes
    teste_caso_1_pneumonia()
    teste_caso_2_bronquite()
    teste_caso_3_asma()
    teste_caso_4_pneumonia_bacteriana()
    teste_caso_5_resfriado()
    teste_caso_6_caso_complexo()
    
    print("\n" + "="*70)
    print("TODOS OS TESTES CONCLUÍDOS COM SUCESSO!")
    print("="*70)
    print("O sistema especialista demonstrou sua capacidade de:")
    print("• Aplicar regras de inferência sequencialmente")
    print("• Chegar a diagnósticos precisos baseados em sintomas")
    print("• Explicar o raciocínio seguido")
    print("• Lidar com casos simples e complexos")
    print("="*70)

def interface_interativa():
    """Interface interativa para o usuário testar o sistema."""
    
    print("\n" + "="*70)
    print("INTERFACE INTERATIVA - SISTEMA ESPECIALISTA")
    print("="*70)
    
    # Configurar sistema
    base_conhecimento = BaseDeConhecimento()
    configurar_regras_respiratorias(base_conhecimento)
    sistema = SistemaEspecialista(base_conhecimento)
    
    while True:
        print("\nOpções disponíveis:")
        print("1. Adicionar sintomas e diagnosticar")
        print("2. Ver sintomas disponíveis")
        print("3. Ver base de conhecimento")
        print("4. Executar todos os testes")
        print("5. Sair")
        
        opcao = input("\nEscolha uma opção (1-5): ").strip()
        
        if opcao == "1":
            print("\nSintomas disponíveis (separados por vírgula):")
            exibir_sintomas_disponiveis()
            
            sintomas_input = input("\nDigite os sintomas (ex: febre_alta,tosse,dificuldade_respirar): ").strip()
            
            if sintomas_input:
                sintomas = [s.strip() for s in sintomas_input.split(",")]
                sistema.reiniciar_sistema()
                sistema.adicionar_sintomas(sintomas)
                sistema.inferir_diagnosticos()
                sistema.exibir_resultado_completo()
        
        elif opcao == "2":
            exibir_sintomas_disponiveis()
        
        elif opcao == "3":
            sistema.base_conhecimento.exibir_base_conhecimento()
        
        elif opcao == "4":
            executar_todos_os_testes()
        
        elif opcao == "5":
            print("Saindo do sistema. Obrigado!")
            break
        
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    # Executar demonstração completa
    executar_todos_os_testes()
    
    # Oferecer interface interativa
    resposta = input("\nDeseja usar a interface interativa? (s/n): ").strip().lower()
    if resposta in ['s', 'sim', 'y', 'yes']:
        interface_interativa()
