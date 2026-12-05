while True:
   numero1 = input("Digite um número ou \"sair\" \n").lower()
   if numero1 == "sair":
      break
    
   numero1 = float(numero1)
   numero2 = float(input("Digite outro número: "))
   calculo = input("O que você quer fazer? Somar, subtrair, dividir ou multiplicar? (somar/subtrair/dividir/multiplicar) \n" ).lower()

   if calculo == "somar":
    # SOMA
      soma = numero1 + numero2
      print(f"A soma de {numero1} com {numero2} é igual a {soma}")
   elif calculo == "subtrair":
    # SUBTRAÇÃO
      subtracao = numero1 - numero2
      print(f"A subtração de {numero1} e {numero2} é {subtracao}")
   elif calculo == "multiplicar":
    # MULTIPLICAÇÃO
      multiplicacao = numero1 * numero2
      print(f"A multiplicação de {numero1} e {numero2} é {multiplicacao}")
   elif calculo == "dividir":
      if numero2 == 0:
         print("Não é possível dividir por 0")
      else: 
         dividir = numero1 / numero2
         print(f"A divisão de {numero1} e {numero2} é {dividir}")
   else:
       print("Comando inválido, tente \"somar\", \"subtrair\", \"dividir\" ou \"multiplicar\".")
   sair = input("Digite \"sair\" para encerrar o programa ou clique enter para continuar ").lower()
   if sair == "sair":
       break
   