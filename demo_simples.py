"""
Demonstração Simples do Sistema Especialista
Este arquivo mostra um exemplo básico de como o sistema funciona
"""

from base_conhecimento import BaseDeConhecimento
from sistema_especialista import SistemaEspecialista
from regras_diagnostico import configurar_regras_respiratorias

def demo_basica():
    """Demonstração básica do sistema especialista."""
    
    print("="*60)
    print("DEMONSTRAÇÃO DO SISTEMA ESPECIALISTA")
    print("="*60)
    
    # 1. Criar a base de conhecimento
    print("\n1. Criando base de conhecimento...")
    base = BaseDeConhecimento()
    
    # 2. Configurar regras de diagnóstico
    print("\n2. Configurando regras de diagnóstico...")
    configurar_regras_respiratorias(base)
    
    # 3. Criar o sistema especialista
    print("\n3. Inicializando sistema especialista...")
    sistema = SistemaEspecialista(base)
    
    # 4. Simular sintomas de um paciente
    print("\n4. Simulando sintomas do paciente...")
    sintomas_paciente = [
        "febre_alta",
        "tosse", 
        "dificuldade_respirar"
    ]
    
    print(f"Sintomas relatados: {', '.join(sintomas_paciente)}")
    
    # 5. Adicionar sintomas ao sistema
    print("\n5. Adicionando sintomas ao sistema...")
    sistema.adicionar_sintomas(sintomas_paciente)
    
    # 6. Executar inferência
    print("\n6. Executando processo de inferência...")
    diagnosticos = sistema.inferir_diagnosticos()
    
    # 7. Exibir resultado
    print("\n7. Resultado do diagnóstico:")
    sistema.exibir_resultado_completo()
    
    return sistema

if __name__ == "__main__":
    demo_basica()
