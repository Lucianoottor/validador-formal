import sys

class DFA_LR:
    class Alfabeto:
        LOGIN = "login"
        AUTH = "auth"
        REQUEST = "request"
        LOGOUT = "logout"
    
    class Estados:
        Q0 = "q0"
        Q1 = "q1"
        Q2 = "q2"
        Q3 = "q3"
        Q4 = "q4"

    def __init__(self):
        self.states = {
            self.Estados.Q0: {self.Alfabeto.LOGIN: self.Estados.Q1},
            self.Estados.Q1: {self.Alfabeto.AUTH: self.Estados.Q2},
            self.Estados.Q2: {self.Alfabeto.REQUEST: self.Estados.Q3},
            self.Estados.Q3: {self.Alfabeto.REQUEST: self.Estados.Q3, self.Alfabeto.LOGOUT: self.Estados.Q4},
            self.Estados.Q4: {}
        }
        self.start_state = self.Estados.Q0
        self.accept_states = {self.Estados.Q4}
     
    def transition(self, state: str, symbol: str) -> str:
        return self.states.get(state, {}).get(symbol, None)


def valida_LR(entrada) -> tuple[bool, int]:
    dfa = DFA_LR()
    current_state = dfa.start_state
    passos = 0
    
    tokens = entrada.split() if isinstance(entrada, str) else entrada
    
    for symbol in tokens:
        next_state = dfa.transition(current_state, symbol)
        if next_state is None:
            return False, passos 
        
        current_state = next_state
        passos += 1 
            
    return current_state in dfa.accept_states, passos


if __name__ == "__main__":
    argumentos = [arg.lower() for arg in sys.argv[1:]]
    
    if not argumentos:
        print("Erro: Passe os tokens como argumento. Ex: python3 regular.py LOGIN AUTH REQUEST LOGOUT")
        sys.exit(1)
        
    resultado, qtd_passos = valida_LR(argumentos)
    print(f"Resultado: {resultado} | Passos: {qtd_passos}")