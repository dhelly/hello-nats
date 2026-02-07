import asyncio
import nats

async def main():
    nc = await nats.connect("nats://localhost:4222")
    print("Responder conectado ao NATS!")

    async def help_request(msg):
        subject = msg.subject
        reply = msg.reply
        data = msg.data.decode()
        print(f"Recebida requisição em [{subject}]: {data}")
        
        # O NATS Request/Reply usa o campo 'reply' para saber para onde enviar a resposta
        response = f"Processado o seu pedido de: {data}"
        await nc.publish(reply, response.encode())
        print(f"Resposta enviada para [{reply}]")

    # Escuta por requisições no tópico 'help'
    # Usando queue subscribe se quiser balancear carga entre múltiplos responders
    await nc.subscribe("help", cb=help_request)
    print("Aguardando requisições em 'help'...")

    try:
        while True:
            await asyncio.sleep(1)
    except (KeyboardInterrupt, asyncio.CancelledError):
        pass
    finally:
        await nc.close()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
