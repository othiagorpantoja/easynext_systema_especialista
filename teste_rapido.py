"""
Teste Rápido do Sistema Especialista
Execute este arquivo para um teste básico e rápido
"""

def teste_importacoes():
    """Testa se todas as importações funcionam."""
    print("Testando importações...")
    
    try:
        from base_conhecimento import BaseDeConhecimento
        print("✅ BaseDeConhecimento OK")
        
        from sistema_especialista import SistemaEspecialista
        print("✅ SistemaEspecialista OK")
        
        from regras_diagnostico import configurar_regras_respiratorias
        print("✅ regras_diagnostico OK")
        
        return True
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def teste_basico():
    """Executa um teste básico do sistema."""
    print("\nExecutando teste básico...")
    
    try:
        from base_conhecimento import BaseDeConhecimento
        from sistema_especialista import SistemaEspecialista
        from regras_diagnostico import configurar_regras_respiratorias
        
        # Criar sistema
        base = BaseDeConhecimento()
        configurar_regras_respiratorias(base)
        sistema = SistemaEspecialista(base)
        
        # Teste simples: pneumonia
        sintomas = ["febre_alta", "tosse", "dificuldade_respirar"]
        sistema.adicionar_sintomas(sintomas)
        
        diagnosticos = sistema.inferir_diagnosticos()
        
        print(f"Sintomas: {sintomas}")
        print(f"Diagnósticos: {diagnosticos}")
        
        # Verificar se funcionou
        if "pneumonia" in diagnosticos:
            print("✅ Teste básico PASSOU!")
            return True
        else:
            print("❌ Teste básico FALHOU!")
            return False
            
    except Exception as e:
        print(f"❌ Erro no teste: {e}")
        return False

def main():
    """Função principal do teste rápido."""
    print("="*50)
    print("TESTE RÁPIDO DO SISTEMA ESPECIALISTA")
    print("="*50)
    
    # Teste 1: Importações
    if not teste_importacoes():
        print("\n❌ FALHA: Problemas com importações")
        return False
    
    # Teste 2: Funcionalidade básica
    if not teste_basico():
        print("\n❌ FALHA: Problemas na funcionalidade")
        return False
    
    print("\n" + "="*50)
    print("🎉 TODOS OS TESTES PASSARAM!")
    print("O sistema especialista está funcionando!")
    print("="*50)
    
    return True

if __name__ == "__main__":
    main()
