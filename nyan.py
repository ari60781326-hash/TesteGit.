entrada= int(input())

def fatorial(entrada):
    if entrada==1:
        return 1
    else:
        return entrada*fatorial(entrada-1)
        
        
resultado= fatorial(entrada)
print(resultado)

def fibonacci (entrada):
    if entrada==1:
        return 1
        
    else:
        return entrada + fibonacci(entrada-1)