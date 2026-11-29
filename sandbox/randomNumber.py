import random

def get_random_number(min_val, max_val):
    return random.randint(min_val, max_val)

if __name__ == "__main__":
    min_val = int(input("Inserisci il valore minimo: "))
    max_val = int(input("Inserisci il valore massimo: "))
    result = get_random_number(min_val, max_val)
    print(f"Numero randomico tra {min_val} e {max_val}: {result}")