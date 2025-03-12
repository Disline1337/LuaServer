import asyncio
import base64
import datetime
import json
import os
import random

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

    with open("C:\\Program Files (x86)\\Steam\\steamapps\\common\\Counter-Strike Global Offensive\\senko.lua",
              "rt") as script_file:
        script = script_file.read()

    chunks = split_string_into_chunks(script, 128)

    for chunk in chunks:
        # generating junk for misunderstanding
        junk = generate_interaction_key(128)
        print("junk ", len(junk), junk)
        # generating chunk encryption key
        chunk_encryption_key = generate_encryption_dict(custom_dict, 64)
        print("chunk encrypt key ", chunk_encryption_key)
        # creating chunk base64 with chunk key
        chunk_base64 = CustomBase64(chunk_encryption_key)
        # encrypting chunk of code
        encrypted_chunk = encrypt(session_b64, chunk, interaction_key)
        print("encrypted chunk ", encrypted_chunk)
        # concat the encrypted chunk with junk
        data = encrypted_chunk + junk
        print("data ", len(data))
        # encrypting encrypted chunk of code with junk and append chunk encryption key in end
        junked = chunk_base64.encode(data) + chunk_encryption_key
        print("junked ", junk)
        # encrypting the encrypted and junked chunk with session interaction key
        to_send = encrypt(session_b64, junked, interaction_key)
        print("to_send ", to_send)

        await websocket.send(to_send)
        received = await websocket.recv()
        # if client send not chunk encryption key (should be encrypted with session interaction key)
        # we should close the connection
        if decrypt(session_b64, received, interaction_key) != chunk[1:] + chunk[len(chunk)-1:]:
            print("Client send wrong chunk encryption key.")
            await websocket.close()
            return


    await websocket.send(encrypt(session_b64, "status", interaction_key))
    data = await websocket.recv()
    decr = decrypt(session_b64, data, interaction_key)
    print("decr ", data)
    if decrypt(session_b64, data, interaction_key) != "Final Boss Chan":
        print("BAN HIM NAHUI", websocket.remote_address)
        await websocket.close()
        return

    print("done")
    await websocket.close()

    # encryption_key = generate_interaction_key(16)
    # dumped = json.dumps(generate_delusion_table(1, encryption_key))
    # print("0", dumped)
    # await websocket.send(session_b64.encode(dumped))
    #
    # data = await websocket.recv()
    # print(decrypt(session_b64, data, encryption_key))
    # if decrypt(session_b64, data, encryption_key) != "hello senko":
    #     await websocket.close()
    #     return
    #
    # new_encryption_key = generate_interaction_key(16)
    # dumped = json.dumps(generate_delusion_table(0, new_encryption_key))
    # print("1", dumped)
    # await websocket.send(encrypt(session_b64, dumped, encryption_key))
    #
    # encryption_key = new_encryption_key
    #
    # status = await websocket.recv()
    # print("status", status)
    # print("status", encryption_key)
    # if decrypt(session_b64, status, encryption_key) != "senko_installed":
    #     await websocket.close()
    #     return
    #
    # new_encryption_key = generate_interaction_key(16)
    # dumped = json.dumps(generate_delusion_table(1, new_encryption_key))
    # print("2", dumped)
    # await websocket.send(encrypt(session_b64, dumped, encryption_key))
    #
    # encryption_key = new_encryption_key
    #
    # raw_auth_data = await websocket.recv()
    # auth_data = decrypt(session_b64, raw_auth_data, encryption_key)
    # if not await auth(auth_data):
    #     await websocket.close()
    #     print("user was not authenticated")
    #     return
    #
    # new_encryption_key = generate_interaction_key(16)
    # dumped = json.dumps(generate_delusion_table(2, new_encryption_key))
    # print("3", dumped)
    # await websocket.send(encrypt(session_b64, dumped, encryption_key))
    #
    # encryption_key = new_encryption_key
    #
    # raw_data = await websocket.recv()
    # decrypted_data = decrypt(session_b64, raw_data, encryption_key)
    # print("4", decrypted_data)
    # if decrypted_data != "senko updated":
    #     await websocket.close()
    #     return
    #
    # with open("C:\\Program Files (x86)\\Steam\\steamapps\\common\\Counter-Strike Global Offensive\\senko.lua",
    #           "rt") as script_file:
    #     script = script_file.read()
    #
    # chunked_script = split_string_into_chunks(encrypt(session_b64, script, encryption_key))
    # chunked_script.reverse()
    # await websocket.send("status")
    # for chunk in chunked_script:
    #     received = await websocket.recv()
    #     if received != "ok":
    #         await websocket.close()
    #         return
    #     await websocket.send(chunk)
    #
    # data = await websocket.recv()
    # if data == "ok":
    #     await websocket.send("goodbye")
    #
    # await websocket.close()


async def main():
    async with serve(handle_client, "localhost", 8765) as server:
        print(datetime.datetime.now(), "started")
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())