import asyncio
import json
from hashlib import sha256

from websockets.asyncio.client import connect

from utils import CustomBase64

def xor(data, key):
    return ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(data))

def encrypt(custom_b64: CustomBase64, data, key):
    xored_data = xor(data, key)
    encoded_base64 = custom_b64.encode(xored_data)
    xored_base64 = xor(encoded_base64, key)
    return custom_b64.encode(xored_base64)


def decrypt(custom_b64: CustomBase64 ,data, key):
    decoded_base64 = custom_b64.decode(data)
    unxored_base64 = xor(decoded_base64, key)
    decoded_data = custom_b64.decode(unxored_base64)
    return xor(decoded_data, key)


def dissect_strings(string: str):
    s1: str = ""
    s2: str = ""
    for i in range(len(string)):
        if i % 2 == 0:
            s1 += str(string[i])
        elif i % 2 == 1:
            s2 += str(string[i])
    # print(len(string), len(s1), len(s2))
    return s1, s2


script = []

async def hello():
    async with connect("ws://localhost:8765") as ws:
        b64_cipher = await ws.recv()
        b64 = CustomBase64(custom_dict=b64_cipher)

        await ws.send(b64.encode("Yedzora installed"))

        encrypted_delusion_table = await ws.recv()
        delusion_table = b64.decode(encrypted_delusion_table)
        j = json.loads(delusion_table)
        interaction_key = j["0"]

        to_send = encrypt(b64, "hello Senko", interaction_key)
        await ws.send(to_send)

        encrypted_delusion_table = await ws.recv()
        delusion_table = decrypt(b64, encrypted_delusion_table, interaction_key)
        j = json.loads(delusion_table)
        interaction_key = j["1"]

        to_send = encrypt(b64, "Senko installed", interaction_key)
        await ws.send(to_send)

        action = await ws.recv()
        action = decrypt(b64, action, interaction_key)
        if action != "auth":
            await ws.close()
            return

        auth_json = json.dumps({"username": "admin", "password": "password", "steam_id": "76561199221698637"})
        to_send = encrypt(b64, auth_json, interaction_key)
        await ws.send(to_send)

        encrypted_delusion_table = await ws.recv()
        delusion_table = decrypt(b64, encrypted_delusion_table, interaction_key)
        j = json.loads(delusion_table)
        interaction_key = j["2"]

        to_send = encrypt(b64, "Senko updated", interaction_key)
        await ws.send(to_send)

        while True:
            recv = await ws.recv()
            xored_data, xor_key = dissect_strings(recv)
            dexored_data = xor(xored_data, xor_key)
            decrypted = decrypt(b64, dexored_data, interaction_key)
            if decrypted == "status":
                break
            b64_chunk_cipher = decrypted[len(decrypted) - 64:]
            cb64 = CustomBase64(custom_dict=b64_chunk_cipher)
            junked = cb64.decode(decrypted[:len(decrypted) - 64])
            print(len(junked), junked)
            to_slice: int = int(len(junked) / 2)
            sliced = junked[:to_slice]
            print(sliced)
            src = decrypt(b64, sliced, interaction_key)
            script.append(src)
            # print(src)
            sig = encrypt(b64, sha256(src.encode()).hexdigest(), interaction_key)
            # print(sig)
            await ws.send(sig)

        to_send = encrypt(b64, "Final Boss Chan", interaction_key)
        await ws.send(to_send)

        src = ''.join(script)
        print(src)


if __name__ == "__main__":
    asyncio.run(hello())