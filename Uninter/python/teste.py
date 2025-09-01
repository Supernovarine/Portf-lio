def analiseLimiar(predicao, limiares):
    n = len(predicao)
    m = len(limiares)
    resultado = []
    
    i = 0  # ponteiro para percorrer predicao
    
    for limiar in limiares:
        # avança i enquanto o valor da previsão for <= limiar
        while i < n and predicao[i] <= limiar:
            i += 1
        resultado.append(i)
    
    return resultado
