import random


class CustomBase64:
    def __init__(self, custom_dict=None):
        self.standard_dict = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
        self.custom_dict = custom_dict if custom_dict else self.standard_dict

    def encode(self, data):
        # Convert string data to binary
        binary_string = ''.join([format(ord(char), '08b') for char in data])
        padding_length = (6 - len(binary_string) % 6) % 6
        binary_string += '0' * padding_length

        # Encode binary to custom base64
        encoded = ''
        for i in range(0, len(binary_string), 6):
            index = int(binary_string[i:i+6], 2)
            encoded += self.custom_dict[index]

        # Add padding to the result
        encoded += '=' * (len(data) % 3)
        return encoded

    def decode(self, data):
        # Remove padding
        data = data.rstrip('=')
        binary_string = ''

        # Convert from custom base64 to binary
        for char in data:
            index = self.custom_dict.index(char)
            binary_string += format(index, '06b')

        # Convert binary to text
        decoded = ''
        for i in range(0, len(binary_string), 8):
            byte = binary_string[i:i+8]
            if len(byte) < 8:
                break
            decoded += chr(int(byte, 2))
        return decoded

def split_string_into_chunks(long_string, chunk_size=1024):
    return [long_string[i:i + chunk_size] for i in range(0, len(long_string), chunk_size)]

def generate_encryption_dict(input_string: str, num_chars: int = 64) -> str:
    if len(set(input_string)) < num_chars:  # Проверка на уникальность символов
        raise ValueError("Input string must have at least {} unique characters.".format(num_chars))
    random_characters = random.sample(list(input_string), num_chars)
    return ''.join(random_characters)