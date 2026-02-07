import asyncio
import nats
from nats.errors import ConnectionClosedError, TimeoutError, NoServersError

async def main():
    # Conecta ao servidor NATS (padrão localhost:4222)
    try:
        nc = await nats.connect("nats://localhost:4222")
        print("Conectado ao NATS!")
    except NoServersError:
        print("Erro: Nenhum servidor NATS encontrado. Certifique-se de que o NATS está rodando.")
        return

    # Função de callback para processar mensagens recebidas
    async def message_handler(msg):
        subject = msg.subject
        data = msg.data.decode()
        print(f"Recebida mensagem em [{subject}]: {data}")

    # Inscreve-se no tópico 'updates'
    await nc.subscribe("updates", cb=message_handler)
    print("Inscrito no tópico 'updates'. Aguardando mensagens...")

    # Mantém o script rodando
    try:
        while True:
            await asyncio.sleep(1)
    except (KeyboardInterrupt, asyncio.CancelledError):
        print("\nDesconectando...")
    finally:
        await nc.close()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
