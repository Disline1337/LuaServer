#!/usr/bin/env python

"""Client using the asyncio API."""

import asyncio
import json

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
            decrypted = decrypt(b64, recv, interaction_key)
            print(decrypted)
            if decrypted is "status":
                to_send = encrypt(b64, "Final Boss Chan", interaction_key)
                print("to_send ", to_send)
                await ws.send(to_send)
                break
            b64_chunk_cipher = decrypted[len(decrypted) - 64:]
            cb64 = CustomBase64(custom_dict=b64_chunk_cipher)
            junked = cb64.decode(decrypted[:len(decrypted) - 64])
            sliced = junked[:len(junked) - 172]
            src = decrypt(b64, sliced, interaction_key)
            # print(src)
            await ws.send(encrypt(b64, src[1:] + src[len(src)-1:], interaction_key))


if __name__ == "__main__":
    asyncio.run(hello())