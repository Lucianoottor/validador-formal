import os
from regular import valida_LR
from livre_contexto import valida_LC
from recursiva import valida_R

def rodar_testes_automatizados():
    diretorio_testes = os.path.join(os.path.dirname(__file__), '..', 'testes')

    testes = [
        ("AUTÔMATO REGULAR (DFA_LR)", "testes_regular.txt", valida_LR),
        ("AUTÔMATO LIVRE DE CONTEXTO (PDA_LLC)", "testes_livre_contexto.txt", valida_LC),
        ("MÁQUINA DE TURING (TuringMachine_R)", "testes_recursiva.txt", valida_R)
    ]

    for nome_automato, arquivo_txt, funcao_validacao in testes:
        caminho = os.path.join(diretorio_testes, arquivo_txt)
        
        print(f"\n==========================================================================================")
        print(f" {nome_automato}")
        print(f"==========================================================================================")
        
        if not os.path.exists(caminho):
            print(f"Erro: Arquivo {arquivo_txt} não encontrado em {diretorio_testes}")
            continue

        print(f"{'CADEIA TESTADA':<55} | {'ESPERADO':<10} | {'OBTIDO':<10} | {'PASSOS':<10}")
        print(f"------------------------------------------------------------------------------------------")

        with open(caminho, 'r', encoding='utf-8') as f:
            linhas = [linha.strip() for linha in f if linha.strip()]
            
            for indice, cadeia in enumerate(linhas):

                esperado = "ACEITA" if indice < 3 else "REJEITADA"
            
                aceito, qtd_passos = funcao_validacao(cadeia)
                obtido = "ACEITA" if aceito else "REJEITADA"
                
                print(f"{cadeia:<55} | {esperado:<10} | {obtido:<10} | {qtd_passos:<10}")

if __name__ == "__main__":
    rodar_testes_automatizados()