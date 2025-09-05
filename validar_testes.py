"""
Validador de Testes do Sistema Especialista
Este arquivo executa todos os testes e valida o funcionamento do sistema
"""

import sys
import traceback
from base_conhecimento import BaseDeConhecimento
from sistema_especialista import SistemaEspecialista
from regras_diagnostico import configurar_regras_respiratorias

def validar_importacoes():
    """Valida se todas as importações estão funcionando."""
    print("="*60)
    print("VALIDANDO IMPORTAÇÕES")
    print("="*60)
    
    try:
        from base_conhecimento import BaseDeConhecimento
        print("✅ BaseDeConhecimento importada com sucesso")
        
        from sistema_especialista import SistemaEspecialista
        print("✅ SistemaEspecialista importado com sucesso")
        
        from regras_diagnostico import configurar_regras_respiratorias
        print("✅ regras_diagnostico importado com sucesso")
        
        return True
    except Exception as e:
        print(f"❌ Erro na importação: {e}")
        traceback.print_exc()
        return False

def validar_base_conhecimento():
    """Valida a funcionalidade da base de conhecimento."""
    print("\n" + "="*60)
    print("VALIDANDO BASE DE CONHECIMENTO")
    print("="*60)
    
    try:
        # Criar base de conhecimento
        base = BaseDeConhecimento()
        print("✅ Base de conhecimento criada")
        
        # Testar adição de fatos
        base.adicionar_fato("febre_alta")
        base.adicionar_fato("tosse")
        print("✅ Fatos adicionados com sucesso")
        
        # Testar verificação de fatos
        if base.verificar_fato("febre_alta"):
            print("✅ Verificação de fatos funcionando")
        else:
            print("❌ Erro na verificação de fatos")
            return False
        
        # Testar adição de regras
        base.adicionar_regra(["febre_alta", "tosse"], "infecção_respiratória", "Teste")
        print("✅ Regras adicionadas com sucesso")
        
        # Verificar se regras foram adicionadas
        regras = base.obter_regras()
        if len(regras) > 0:
            print("✅ Regras obtidas com sucesso")
        else:
            print("❌ Erro ao obter regras")
            return False
        
        return True
    except Exception as e:
        print(f"❌ Erro na base de conhecimento: {e}")
        traceback.print_exc()
        return False

def validar_sistema_especialista():
    """Valida a funcionalidade do sistema especialista."""
    print("\n" + "="*60)
    print("VALIDANDO SISTEMA ESPECIALISTA")
    print("="*60)
    
    try:
        # Criar sistema
        base = BaseDeConhecimento()
        sistema = SistemaEspecialista(base)
        print("✅ Sistema especialista criado")
        
        # Adicionar regra de teste
        base.adicionar_regra(["febre_alta", "tosse"], "infecção_respiratória", "Teste")
        
        # Adicionar sintomas
        sistema.adicionar_sintomas(["febre_alta", "tosse"])
        print("✅ Sintomas adicionados")
        
        # Executar inferência
        diagnosticos = sistema.inferir_diagnosticos()
        print("✅ Inferência executada")
        
        # Verificar se diagnóstico foi encontrado
        if "infecção_respiratória" in diagnosticos:
            print("✅ Diagnóstico correto encontrado")
        else:
            print("❌ Diagnóstico não encontrado")
            return False
        
        return True
    except Exception as e:
        print(f"❌ Erro no sistema especialista: {e}")
        traceback.print_exc()
        return False

def validar_regras_diagnostico():
    """Valida as regras de diagnóstico."""
    print("\n" + "="*60)
    print("VALIDANDO REGRAS DE DIAGNÓSTICO")
    print("="*60)
    
    try:
        # Criar base e configurar regras
        base = BaseDeConhecimento()
        configurar_regras_respiratorias(base)
        
        regras = base.obter_regras()
        print(f"✅ {len(regras)} regras configuradas")
        
        # Verificar se regras importantes estão presentes
        regras_texto = [f"{' E '.join(r['antecedentes'])} -> {r['consequente']}" for r in regras]
        
        regras_esperadas = [
            "febre_alta E tosse -> infecção_respiratória",
            "infecção_respiratória E dificuldade_respirar -> pneumonia",
            "infecção_respiratória E dor_no_peito -> bronquite"
        ]
        
        for regra_esperada in regras_esperadas:
            if any(regra_esperada in regra for regra in regras_texto):
                print(f"✅ Regra encontrada: {regra_esperada}")
            else:
                print(f"❌ Regra não encontrada: {regra_esperada}")
                return False
        
        return True
    except Exception as e:
        print(f"❌ Erro nas regras de diagnóstico: {e}")
        traceback.print_exc()
        return False

def validar_caso_teste_pneumonia():
    """Valida o caso de teste de pneumonia."""
    print("\n" + "="*60)
    print("VALIDANDO CASO DE TESTE: PNEUMONIA")
    print("="*60)
    
    try:
        # Configurar sistema
        base = BaseDeConhecimento()
        configurar_regras_respiratorias(base)
        sistema = SistemaEspecialista(base)
        
        # Sintomas do caso de pneumonia
        sintomas = ["febre_alta", "tosse", "dificuldade_respirar"]
        sistema.adicionar_sintomas(sintomas)
        
        # Executar inferência
        diagnosticos = sistema.inferir_diagnosticos()
        
        # Verificar diagnósticos esperados
        diagnosticos_esperados = ["infecção_respiratória", "pneumonia"]
        
        for diagnostico in diagnosticos_esperados:
            if diagnostico in diagnosticos:
                print(f"✅ Diagnóstico correto: {diagnostico}")
            else:
                print(f"❌ Diagnóstico não encontrado: {diagnostico}")
                return False
        
        print(f"✅ Caso de pneumonia validado com sucesso")
        return True
    except Exception as e:
        print(f"❌ Erro no caso de teste pneumonia: {e}")
        traceback.print_exc()
        return False

def validar_caso_teste_bronquite():
    """Valida o caso de teste de bronquite."""
    print("\n" + "="*60)
    print("VALIDANDO CASO DE TESTE: BRONQUITE")
    print("="*60)
    
    try:
        # Configurar sistema
        base = BaseDeConhecimento()
        configurar_regras_respiratorias(base)
        sistema = SistemaEspecialista(base)
        
        # Sintomas do caso de bronquite
        sintomas = ["febre_alta", "tosse", "dor_no_peito"]
        sistema.adicionar_sintomas(sintomas)
        
        # Executar inferência
        diagnosticos = sistema.inferir_diagnosticos()
        
        # Verificar diagnósticos esperados
        diagnosticos_esperados = ["infecção_respiratória", "bronquite"]
        
        for diagnostico in diagnosticos_esperados:
            if diagnostico in diagnosticos:
                print(f"✅ Diagnóstico correto: {diagnostico}")
            else:
                print(f"❌ Diagnóstico não encontrado: {diagnostico}")
                return False
        
        print(f"✅ Caso de bronquite validado com sucesso")
        return True
    except Exception as e:
        print(f"❌ Erro no caso de teste bronquite: {e}")
        traceback.print_exc()
        return False

def validar_caso_teste_asma():
    """Valida o caso de teste de asma."""
    print("\n" + "="*60)
    print("VALIDANDO CASO DE TESTE: ASMA")
    print("="*60)
    
    try:
        # Configurar sistema
        base = BaseDeConhecimento()
        configurar_regras_respiratorias(base)
        sistema = SistemaEspecialista(base)
        
        # Sintomas do caso de asma
        sintomas = ["dificuldade_respirar", "chiado_no_peito", "tosse_persistente"]
        sistema.adicionar_sintomas(sintomas)
        
        # Executar inferência
        diagnosticos = sistema.inferir_diagnosticos()
        
        # Verificar diagnósticos esperados
        diagnosticos_esperados = ["broncoespasmo", "asma"]
        
        for diagnostico in diagnosticos_esperados:
            if diagnostico in diagnosticos:
                print(f"✅ Diagnóstico correto: {diagnostico}")
            else:
                print(f"❌ Diagnóstico não encontrado: {diagnostico}")
                return False
        
        print(f"✅ Caso de asma validado com sucesso")
        return True
    except Exception as e:
        print(f"❌ Erro no caso de teste asma: {e}")
        traceback.print_exc()
        return False

def validar_explicacao_raciocinio():
    """Valida o sistema de explicação do raciocínio."""
    print("\n" + "="*60)
    print("VALIDANDO EXPLICAÇÃO DO RACIOCÍNIO")
    print("="*60)
    
    try:
        # Configurar sistema
        base = BaseDeConhecimento()
        configurar_regras_respiratorias(base)
        sistema = SistemaEspecialista(base)
        
        # Sintomas
        sintomas = ["febre_alta", "tosse", "dificuldade_respirar"]
        sistema.adicionar_sintomas(sintomas)
        
        # Executar inferência
        sistema.inferir_diagnosticos()
        
        # Obter explicação
        explicacao = sistema.explicar_raciocinio()
        
        # Verificar se explicação contém elementos esperados
        elementos_esperados = [
            "Sintomas iniciais",
            "Passo 1:",
            "Passo 2:",
            "DIAGNÓSTICOS FINAIS"
        ]
        
        for elemento in elementos_esperados:
            if elemento in explicacao:
                print(f"✅ Elemento encontrado na explicação: {elemento}")
            else:
                print(f"❌ Elemento não encontrado: {elemento}")
                return False
        
        print("✅ Sistema de explicação funcionando corretamente")
        return True
    except Exception as e:
        print(f"❌ Erro na validação da explicação: {e}")
        traceback.print_exc()
        return False

def executar_validacao_completa():
    """Executa toda a validação do sistema."""
    print("INICIANDO VALIDAÇÃO COMPLETA DO SISTEMA ESPECIALISTA")
    print("="*70)
    
    testes = [
        ("Importações", validar_importacoes),
        ("Base de Conhecimento", validar_base_conhecimento),
        ("Sistema Especialista", validar_sistema_especialista),
        ("Regras de Diagnóstico", validar_regras_diagnostico),
        ("Caso Teste: Pneumonia", validar_caso_teste_pneumonia),
        ("Caso Teste: Bronquite", validar_caso_teste_bronquite),
        ("Caso Teste: Asma", validar_caso_teste_asma),
        ("Explicação do Raciocínio", validar_explicacao_raciocinio)
    ]
    
    resultados = []
    
    for nome_teste, funcao_teste in testes:
        try:
            resultado = funcao_teste()
            resultados.append((nome_teste, resultado))
        except Exception as e:
            print(f"❌ Erro crítico no teste {nome_teste}: {e}")
            resultados.append((nome_teste, False))
    
    # Resumo dos resultados
    print("\n" + "="*70)
    print("RESUMO DA VALIDAÇÃO")
    print("="*70)
    
    testes_aprovados = 0
    total_testes = len(resultados)
    
    for nome_teste, resultado in resultados:
        status = "✅ APROVADO" if resultado else "❌ REPROVADO"
        print(f"{nome_teste}: {status}")
        if resultado:
            testes_aprovados += 1
    
    print("="*70)
    print(f"RESULTADO FINAL: {testes_aprovados}/{total_testes} testes aprovados")
    
    if testes_aprovados == total_testes:
        print("🎉 TODOS OS TESTES FORAM APROVADOS!")
        print("O sistema especialista está funcionando corretamente.")
    else:
        print("⚠️  ALGUNS TESTES FALHARAM!")
        print("Verifique os erros acima para corrigir os problemas.")
    
    print("="*70)
    
    return testes_aprovados == total_testes

if __name__ == "__main__":
    try:
        sucesso = executar_validacao_completa()
        sys.exit(0 if sucesso else 1)
    except Exception as e:
        print(f"❌ ERRO CRÍTICO: {e}")
        traceback.print_exc()
        sys.exit(1)
