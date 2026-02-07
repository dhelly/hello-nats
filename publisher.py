import asyncio
import nats
import sys

async def main():
    # Conecta ao servidor NATS
    try:
        nc = await nats.connect("nats://localhost:4222")
        print("Conectado ao NATS!")
    except Exception as e:
        print(f"Erro ao conectar: {e}")
        return

    # Mensagem padrão ou fornecida via argumento
    message = " ".join(sys.argv[1:]) or "Olá NATS!"
    
    # Publica a mensagem no tópico 'updates'
    await nc.publish("updates", message.encode())
    print(f"Publicada mensagem em [updates]: {message}")

    # Garante que as mensagens foram enviadas antes de fechar
    await nc.drain()
    print("Conexão encerrada.")

if __name__ == '__main__':
    asyncio.run(main())
