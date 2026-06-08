import sys

class PDA_LLC:
    class AlfabetoEntrada:
        BEGIN = "begin"
        END = "end"
        EPSILON = "ε"

    class AlfabetoPilha:
        Z0 = "Z0"
        B = "B"

    class AcoesPilha:
        PUSH = "PUSH"
        POP = "POP"
        NOOP = "NOOP"

    class Estados:
        Q0 = "q0"
        Q1 = "q1"

    def __init__(self):
        self.states = {self.Estados.Q0, self.Estados.Q1}
        self.start_state = self.Estados.Q0
        self.accept_states = {self.Estados.Q1}
        self.stack_init_symbol = self.AlfabetoPilha.Z0
        self.stack_alphabet = {self.AlfabetoPilha.Z0, self.AlfabetoPilha.B}
        
        self.transitions = {
            (self.Estados.Q0, self.AlfabetoEntrada.BEGIN, self.AlfabetoPilha.Z0): (self.Estados.Q0, self.AcoesPilha.PUSH, self.AlfabetoPilha.B),
            (self.Estados.Q0, self.AlfabetoEntrada.BEGIN, self.AlfabetoPilha.B): (self.Estados.Q0, self.AcoesPilha.PUSH, self.AlfabetoPilha.B),
            (self.Estados.Q0, self.AlfabetoEntrada.END, self.AlfabetoPilha.B): (self.Estados.Q0, self.AcoesPilha.POP, None),
            (self.Estados.Q0, self.AlfabetoEntrada.EPSILON, self.AlfabetoPilha.Z0): (self.Estados.Q1, self.AcoesPilha.NOOP, None)
        }

    def valida_LLC(self, tokens: list) -> tuple[bool, int]:
        pilha = [self.stack_init_symbol]
        current_state = self.start_state
        passos = 0
        
        for symbol in tokens:
            if not pilha:
                return False, passos
                
            topo = pilha[-1]
            chave_transicao = (current_state, symbol, topo)
            
            if chave_transicao in self.transitions:
                next_state, action, stack_symbol = self.transitions[chave_transicao]
                current_state = next_state
                passos += 1 
                
                if action == self.AcoesPilha.PUSH:
                    pilha.append(stack_symbol)
                elif action == self.AcoesPilha.POP:
                    pilha.pop()
            else:
                return False, passos
        
        if pilha:
            topo = pilha[-1]
            transicao_vazia = (current_state, self.AlfabetoEntrada.EPSILON, topo)
            if transicao_vazia in self.transitions:
                next_state, action, _ = self.transitions[transicao_vazia]
                current_state = next_state
                passos += 1 
                
        return (current_state in self.accept_states and pilha == [self.stack_init_symbol]), passos


def valida_LC(entrada) -> tuple[bool, int]:
    pda = PDA_LLC()
    tokens = entrada.split() if isinstance(entrada, str) else entrada
    return pda.valida_LLC(tokens)


if __name__ == "__main__":
    argumentos = [arg.lower() for arg in sys.argv[1:]]
    
    if not argumentos:
        print("Erro: Passe os tokens como argumento. Ex: python3 livre_contexto.py BEGIN BEGIN END END")
        sys.exit(1)
        
    resultado, qtd_passos = valida_LC(argumentos)
    print(f"Resultado: {resultado} | Passos: {qtd_passos}")