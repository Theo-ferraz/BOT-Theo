# Importar a biblioteca necessária
import random

# Dicionário com perguntas e respostas
perguntas_respostas = {
    "como posso ajudar o meio ambiente?": "Você pode ajudar reduzindo o uso de plásticos, economizando água e energia, e reciclando!",
    "qual é o impacto do plástico no meio ambiente?": "O plástico pode levar centenas de anos para se decompor e causa danos à vida marinha e ao ecossistema.",
    "o que é reciclagem?": "Reciclagem é o processo de transformar materiais usados em novos produtos, reduzindo a necessidade de recursos naturais.",
    "como posso reduzir meu consumo de água?": "Você pode reduzir seu consumo de água tomando banhos mais curtos, consertando vazamentos e usando equipamentos eficientes.",
}

def chatbot():
    print("Olá! Sou um chatbot sobre meio ambiente. Como posso ajudar?")
    while True:
        pergunta = input("Você: ").lower()
        if pergunta in perguntas_respostas:
            print("Chatbot:", perguntas_respostas[pergunta])
        elif pergunta == "sair":
            print("Chatbot: Até mais!")
            break
        else:
            print("Chatbot: Desculpe, não entendi. Tente novamente!")

# Executar o chatbot
chatbot()