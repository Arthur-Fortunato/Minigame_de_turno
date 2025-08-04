def entrar_num_inteiro(msg):
    while True:
        try:
            num = int(input(msg))
            return num
        except:
            print("Erro: digite um número inteiro.")
            