from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriver

model = OllamaLLM(model="llama3.2")

template = """
Você é um expert em responder questões sonbre WMS ou seja sistemas de armazenamento logisticos

Aqui estão algumas avaliações relevantes: {reviews}

Aqui está a pergunta a ser respondida: {question}
"""

prompt = ChatPromptTemplate.from_template(template)

chain = prompt | model

while True:
    print("\n" + "-" * 50)
    print("📌 Digite sua pergunta ou comentário abaixo.")
    print("🔸 Caso deseje encerrar, digite apenas a letra 'q' e pressione Enter.")
    print("-" * 50)
    question = input("✏️ Sua entrada: ")
    print("\n")

    if question == 'q':
        break

    reviews = retriver.invoke(question)
    result = chain.invoke({"reviews": reviews, "question": question})
    print(result)