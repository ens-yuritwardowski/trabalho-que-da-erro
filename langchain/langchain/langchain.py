# -*- coding: utf-8 -*-

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from database import insert_clients, show_clients, search_client_code
import os

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key, temperature=0.7)

prompt = ChatPromptTemplate.from_template("""Você é um assistente inteligente integrado a um sistema de cadastro de clientes.
    Responda de forma clara, objetiva e amigável.
    Pergunta:
    {question}""")

chain = prompt | llm

def register_clients():
    print("\nCadastro de Cliente\n")

    firstname = input("Primeiro nome: ")
    surname = input("Sobrenome: ")
    birth = input("Data de nascimento (AAAAMMDD): ")
    gender = input("Gênero (M/F/O): ").upper()
    address = input("Endereço: ")
    house_number = input("Número da casa: ")
    telephone = input("Telefone: ")
    email = input("Email: ")

    try:
        code = insert_clients(firstname, surname, birth, gender, address, house_number, telephone, email)

        print(f"\nCliente cadastrado com sucesso.")
        print(f"Código do cliente: {code}")

    except Exception as e:
        print(f"\nErro ao cadastrar cliente: {e}")

def list_clients():
    print("\n=== Lista de Clientes ===\n")

    clients = show_clients()

    if not clients:
        print("Nenhum cliente cadastrado.")
        return

    for client in clients:
        print(f"{client[0]:3d} | " f"{client[1]:15} " f"{client[2]:15} | " f"{client[8]}")

def search_clients():
    try:
        code = int(input("Digite o código do cliente: "))

        result = search_client_code(code)

        if result:
            print("\n=== Cliente Encontrado ===\n")

            print(f"Código: {result[0]}")
            print(f"Nome: {result[1]} {result[2]}")
            print(f"Nascimento: {result[3]}")
            print(f"Gênero: {result[4]}")
            print(f"Endereço: {result[5]}")
            print(f"Número: {result[6]}")
            print(f"Telefone: {result[7]}")
            print(f"Email: {result[8]}")
            print(f"Data de cadastro: {result[9]}")

        else:
            print("Cliente não encontrado.")

    except Exception:
        print("Código inválido.")

def start_chat():
    print("\nAssistente Inteligente com LangChain ")
    
    print("\nComandos disponíveis:")
    print("- cadastrar")
    print("- listar")
    print("- buscar")
    print("- sair")

    while True:

        question = input("\nVocê: ").strip()

        if question.lower() in ["sair", "exit", "quit"]:
            print("Encerrando sistema.")
            break

        elif question.lower() == "cadastrar":
            register_clients()
            continue

        elif question.lower() == "listar":
            list_clients()
            continue

        elif question.lower() == "buscar":
            search_clients()
            continue

        try:
            answer = chain.invoke({"question": question})

            print(f"\nGemini: {answer.content}")

        except Exception as e:
            print(f"\nErro com LangChain/Gemini: {e}")

if __name__ == "__main__":
    start_chat()