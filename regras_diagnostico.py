"""
Sistema Especialista para Diagnóstico de Condições Respiratórias
Regras de Diagnóstico - Define as regras específicas para diagnóstico respiratório
"""

from base_conhecimento import BaseDeConhecimento

def configurar_regras_respiratorias(base_conhecimento):
    """
    Configura a base de conhecimento com regras específicas para diagnóstico respiratório.
    
    Args:
        base_conhecimento (BaseDeConhecimento): Base de conhecimento a ser configurada
    """
    
    print("Configurando regras de diagnóstico respiratório...")
    
    # Regras básicas de sintomas
    base_conhecimento.adicionar_regra(
        ["febre_alta", "tosse"],
        "infecção_respiratória",
        "Febre alta combinada com tosse indica uma infecção no sistema respiratório"
    )
    
    base_conhecimento.adicionar_regra(
        ["tosse", "dor_no_peito"],
        "irritação_respiratória",
        "Tosse com dor no peito sugere irritação das vias respiratórias"
    )
    
    base_conhecimento.adicionar_regra(
        ["dificuldade_respirar", "chiado_no_peito"],
        "broncoespasmo",
        "Dificuldade para respirar com chiado indica broncoespasmo"
    )
    
    # Regras de diagnóstico mais específicas
    base_conhecimento.adicionar_regra(
        ["infecção_respiratória", "dificuldade_respirar"],
        "pneumonia",
        "Infecção respiratória com dificuldade para respirar sugere pneumonia"
    )
    
    base_conhecimento.adicionar_regra(
        ["infecção_respiratória", "dor_no_peito"],
        "bronquite",
        "Infecção respiratória com dor no peito indica bronquite"
    )
    
    base_conhecimento.adicionar_regra(
        ["broncoespasmo", "tosse_persistente"],
        "asma",
        "Broncoespasmo com tosse persistente sugere asma"
    )
    
    base_conhecimento.adicionar_regra(
        ["febre_alta", "calafrios", "tosse_produtiva"],
        "pneumonia_bacteriana",
        "Febre alta, calafrios e tosse produtiva indicam pneumonia bacteriana"
    )
    
    base_conhecimento.adicionar_regra(
        ["tosse_seca", "dor_de_garganta", "coriza"],
        "resfriado_comum",
        "Tosse seca com dor de garganta e coriza são sintomas de resfriado comum"
    )
    
    base_conhecimento.adicionar_regra(
        ["febre_baixa", "tosse", "dor_de_cabeça"],
        "gripe",
        "Febre baixa com tosse e dor de cabeça são sintomas típicos de gripe"
    )
    
    # Regras de gravidade
    base_conhecimento.adicionar_regra(
        ["pneumonia", "febre_muito_alta"],
        "pneumonia_grave",
        "Pneumonia com febre muito alta indica caso grave"
    )
    
    base_conhecimento.adicionar_regra(
        ["asma", "dificuldade_respirar_severa"],
        "crise_asmática",
        "Asma com dificuldade respiratória severa indica crise asmática"
    )
    
    # Regras de complicações
    base_conhecimento.adicionar_regra(
        ["pneumonia", "confusão_mental"],
        "pneumonia_com_complicações",
        "Pneumonia com confusão mental pode indicar complicações neurológicas"
    )
    
    base_conhecimento.adicionar_regra(
        ["bronquite", "febre_persistente"],
        "bronquite_infecciosa",
        "Bronquite com febre persistente indica componente infeccioso"
    )
    
    print(f"Total de {len(base_conhecimento.obter_regras())} regras configuradas.")
    
    return base_conhecimento

def obter_sintomas_disponiveis():
    """
    Retorna uma lista de sintomas disponíveis no sistema.
    
    Returns:
        list: Lista de sintomas que o sistema reconhece
    """
    sintomas = [
        # Sintomas básicos
        "febre_alta",
        "febre_baixa", 
        "febre_muito_alta",
        "febre_persistente",
        "tosse",
        "tosse_seca",
        "tosse_produtiva",
        "tosse_persistente",
        "dificuldade_respirar",
        "dificuldade_respirar_severa",
        "dor_no_peito",
        "dor_de_garganta",
        "dor_de_cabeça",
        
        # Sintomas específicos
        "chiado_no_peito",
        "calafrios",
        "coriza",
        "confusão_mental",
        
        # Diagnósticos intermediários (gerados pelo sistema)
        "infecção_respiratória",
        "irritação_respiratória", 
        "broncoespasmo",
        "pneumonia",
        "bronquite",
        "asma",
        "pneumonia_bacteriana",
        "resfriado_comum",
        "gripe",
        "pneumonia_grave",
        "crise_asmática",
        "pneumonia_com_complicações",
        "bronquite_infecciosa"
    ]
    
    return sintomas

def exibir_sintomas_disponiveis():
    """Exibe os sintomas disponíveis de forma organizada."""
    sintomas = obter_sintomas_disponiveis()
    
    print("\n" + "="*50)
    print("SINTOMAS DISPONÍVEIS NO SISTEMA")
    print("="*50)
    
    categorias = {
        "Sintomas de Febre": ["febre_alta", "febre_baixa", "febre_muito_alta", "febre_persistente"],
        "Sintomas de Tosse": ["tosse", "tosse_seca", "tosse_produtiva", "tosse_persistente"],
        "Sintomas Respiratórios": ["dificuldade_respirar", "dificuldade_respirar_severa", "chiado_no_peito"],
        "Sintomas de Dor": ["dor_no_peito", "dor_de_garganta", "dor_de_cabeça"],
        "Outros Sintomas": ["calafrios", "coriza", "confusão_mental"]
    }
    
    for categoria, lista_sintomas in categorias.items():
        print(f"\n{categoria}:")
        for sintoma in lista_sintomas:
            print(f"  • {sintoma}")
    
    print("="*50)
