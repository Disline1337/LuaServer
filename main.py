import asyncio
import base64
import datetime
import json
import os
from hashlib import sha256
from utils import *
from websockets.asyncio.server import serve

custom_dict = "QWEqweASDasdZXCzxcRTYrtyFGHfghVBNvbnUIOuioJKLjklMmPp1234567890!#"

async def auth(data):
    json_data = json.loads(data)
    username = json_data['username']
    password = json_data['password']
    steam_id = json_data['steam_id']

    if username != "admin" or password != "password" or steam_id != "76561199221698637":
        return False

    return True

def generate_interaction_key(length: int):
    return base64.urlsafe_b64encode(os.urandom(length)).decode()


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


def generate_delusion_table(stage, valid_key):
    table = {"0": generate_interaction_key(16), "1": generate_interaction_key(16), "2": generate_interaction_key(16),
             "3": generate_interaction_key(16), "4": generate_interaction_key(16), "5": generate_interaction_key(16),
             f"{stage}": valid_key}
    dumped = json.dumps(table)
    return dumped


def concat_strings(string1: str, string2: str) -> str | None:
    if len(string1) != len(string2):
        print("concat_strings: dolbaeb? ", len(string1), len(string2))
        return None

    result = ""
    for i in range(len(string1)):
        result += string1[i]
        result += string2[i]
    return result


async def handle_client(websocket):
    # print(websocket.remote_address)
    b64_session_dict = generate_encryption_dict(custom_dict, 64)
    session_b64 = CustomBase64(custom_dict=b64_session_dict)

    await websocket.send(b64_session_dict)

    data = await websocket.recv()
    if session_b64.decode(data) != "Yedzora installed":
        print("Yedzora wasn't installed")
        await websocket.close()
        return

    interaction_key = generate_interaction_key(16)

    delusion_table = generate_delusion_table(0, interaction_key)
    await websocket.send(session_b64.encode(delusion_table))

    data = await websocket.recv()
    if decrypt(session_b64, data, interaction_key) != "hello Senko":
        print("no hello from client")
        await websocket.close()
        return

    new_interaction_key = generate_interaction_key(16)

    await websocket.send(encrypt(session_b64, generate_delusion_table(1, new_interaction_key), interaction_key))
    data = await websocket.recv()
    if decrypt(session_b64, data, new_interaction_key) != "Senko installed":
        print("senko wasn't installed")
        await websocket.close()
        return

    interaction_key = new_interaction_key

    await websocket.send(encrypt(session_b64, "auth", interaction_key))
    data = await websocket.recv()
    if not await auth(decrypt(session_b64, data, new_interaction_key)):
        print("Authentication failed.")
        await websocket.close()
        return

    new_interaction_key = generate_interaction_key(16)

    await websocket.send(encrypt(session_b64, generate_delusion_table(2, new_interaction_key), interaction_key))
    data = await websocket.recv()
    if decrypt(session_b64, data, new_interaction_key) != "Senko updated":
        print("Senko wasn't updated")
        await websocket.close()
        return

    interaction_key = new_interaction_key

    with open("./Lua/senko.lua",
              "rt") as script_file:
        script = script_file.read()

    chunks = split_string_into_chunks(script, 128)

    for chunk in chunks:
        # generating chunk encryption key
        chunk_encryption_dict = generate_encryption_dict(custom_dict, 64)
        # print("chunk encrypt key ", chunk_encryption_dict)
        # creating chunk base64 with chunk key
        chunk_base64 = CustomBase64(chunk_encryption_dict)
        # encrypting chunk of code
        encrypted_chunk = encrypt(session_b64, chunk, interaction_key)
        # print("encrypted chunk ", encrypted_chunk)
        # concat the encrypted chunk with junk
        # generating junk for misunderstanding
        junk = generate_interaction_key(len(encrypted_chunk))[:len(encrypted_chunk)]
        data = encrypted_chunk + junk
        # print("data ", len(data))
        # encrypting encrypted chunk of code with junk and append chunk encryption key in end
        junked = chunk_base64.encode(data) + chunk_encryption_dict
        # print("junked ", junk)
        # encrypting the encrypted and junked chunk with session interaction key
        crypted = encrypt(session_b64, junked, interaction_key)
        # print("crypted ", crypted)
        # generating
        final_key = generate_interaction_key(len(crypted))[:len(crypted)]
        # print(len(crypted), len(final_key))
        xored_crypt = xor(crypted, final_key)

        to_send = concat_strings(xored_crypt, final_key)

        await websocket.send(to_send)
        received = await websocket.recv()
        # if client send not chunk encryption key (should be encrypted with session interaction key)
        # we should close the connection
        if decrypt(session_b64, received, interaction_key) != sha256(chunk.encode()).hexdigest():
            print("Client send wrong chunk encryption key.")
            print(chunk)
            print("awaited", sha256(chunk.encode()).hexdigest(), "got", decrypt(session_b64, received, interaction_key))
            await websocket.close()
            return

    encrypted = encrypt(session_b64, "status", interaction_key)
    last_key = generate_interaction_key(len(encrypted))
    xored = xor(encrypted, last_key)
    to_send = concat_strings(xored, last_key[:len(xored)])
    await websocket.send(to_send)
    data = await websocket.recv()
    if decrypt(session_b64, data, interaction_key) != "Final Boss Chan":
        print("BAN HIM", websocket.remote_address)
        await websocket.close()
        return

    print("done")
    await websocket.close()


async def main():
    async with serve(handle_client, "localhost", 8765) as server:
        print(datetime.datetime.now(), "started")
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())