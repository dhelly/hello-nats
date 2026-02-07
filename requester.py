import asyncio
import nats

async def main():
    nc = await nats.connect("nats://localhost:4222")

    print("Requester conectado. Enviando pedido...")
    
    try:
        # Envia uma requisição e aguarda a resposta (timeout de 2 segundos)
        response = await nc.request("help", b'Preciso de ajuda com NATS!', timeout=2)
        print(f"Resposta recebida: {response.data.decode()}")
    except asyncio.TimeoutError:
        print("Erro: A requisição expirou (timeout). O responder está rodando?")

    await nc.close()

if __name__ == '__main__':
    asyncio.run(main())
