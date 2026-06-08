import sys

class TuringMachine_R:
    class Alfabeto:
        OPEN = "open"
        COMMIT = "commit"
        CLOSE = "close"
        X = "X"
        K = "K"
        L = "L"
        B = "B"

    class Estados:
        Q0 = "q0"
        Q1 = "q1"
        Q2 = "q2"
        Q3 = "q3"
        Q5 = "q5"

    def __init__(self):
        self.transitions = {
            self.Estados.Q0: {
                self.Alfabeto.OPEN: (self.Estados.Q1, self.Alfabeto.X, "R"),
                self.Alfabeto.K: (self.Estados.Q0, self.Alfabeto.K, "R"),     
                self.Alfabeto.L: (self.Estados.Q0, self.Alfabeto.L, "R"),     
                self.Alfabeto.B: (self.Estados.Q5, self.Alfabeto.B, "R")      
            },
            self.Estados.Q1: {
                self.Alfabeto.OPEN: (self.Estados.Q1, self.Alfabeto.OPEN, "R"),
                self.Alfabeto.K: (self.Estados.Q1, self.Alfabeto.K, "R"),    
                self.Alfabeto.COMMIT: (self.Estados.Q2, self.Alfabeto.K, "R")
            },
            self.Estados.Q2: {
                self.Alfabeto.COMMIT: (self.Estados.Q2, self.Alfabeto.COMMIT, "R"),
                self.Alfabeto.L: (self.Estados.Q2, self.Alfabeto.L, "R"),    
                self.Alfabeto.CLOSE: (self.Estados.Q3, self.Alfabeto.L, "L")
            },
            self.Estados.Q3: {
                self.Alfabeto.COMMIT: (self.Estados.Q3, self.Alfabeto.COMMIT, "L"),
                self.Alfabeto.K: (self.Estados.Q3, self.Alfabeto.K, "L"),
                self.Alfabeto.OPEN: (self.Estados.Q3, self.Alfabeto.OPEN, "L"),
                self.Alfabeto.L: (self.Estados.Q3, self.Alfabeto.L, "L"),
                self.Alfabeto.X: (self.Estados.Q0, self.Alfabeto.X, "R")      
            },
            self.Estados.Q5: {}
        }
        self.start_state = self.Estados.Q0
        self.accept_states = {self.Estados.Q5}

    def step(self, state: str, tape: list, head_pos: int) -> tuple:
        symbol = tape[head_pos] if 0 <= head_pos < len(tape) else self.Alfabeto.B
        
        if state not in self.transitions or symbol not in self.transitions[state]:
            return None, tape, head_pos
            
        next_state, write_symbol, direction = self.transitions[state][symbol]
        
        new_tape = tape.copy()
        if 0 <= head_pos < len(new_tape):
            new_tape[head_pos] = write_symbol
            
        new_head_pos = head_pos + 1 if direction == "R" else head_pos - 1
        return next_state, new_tape, new_head_pos


def valida_R(entrada) -> tuple[bool, int]:
    tape = entrada.split() if isinstance(entrada, str) else entrada
    if not tape:
        return False, 0
        
    tm = TuringMachine_R()
    current_state = tm.start_state
    head_pos = 0
    passos = 0
    
    while current_state is not None and current_state not in tm.accept_states:
        next_state, tape, head_pos = tm.step(current_state, tape, head_pos)
        if next_state is None:
            break
        
        current_state = next_state
        passos += 1 
        
    return current_state in tm.accept_states, passos


if __name__ == "__main__":
    argumentos = [arg.lower() for arg in sys.argv[1:]]
    
    if not argumentos:
        print("Erro: Passe os tokens como argumento. Ex: python3 recursiva.py OPEN COMMIT CLOSE")
        sys.exit(1)
        
    resultado, qtd_passos = valida_R(argumentos)
    print(f"Resultado: {resultado} | Passos: {qtd_passos}")