def scramble(x: int, y: int): return x ^ y
def generate(x: int, y: int): return (x + y) % 256
def mutate(x: int, y: int): return (x - y) % 256

def generate_keys(P: int, Q: int, S: int, N: int):
    keys = []

    # Primera fase con P
    P0 = scramble(P, S)       
    K1 = generate(P0, Q)
    keys.append(K1)
    S0 = mutate(S, Q)
    N -= 1

    # Bucle hasta agotar N
    toggle = True
    while N > 0:
        if toggle:  
            # Ronda con Q
            Q0 = scramble(Q, S0)
            K = generate(Q0, P0)
            keys.append(K)
            S0 = mutate(S0, P0)
        else:
            # Ronda con P
            P0 = scramble(P, S0)
            K = generate(P0, Q)
            keys.append(K)
            S0 = mutate(S0, Q)
        
        N -= 1
        toggle = not toggle
    
    return keys, P0, S0