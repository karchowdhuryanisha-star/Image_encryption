import numpy as np

from encryption import generate_random_data


def decrypt_image(image, key):

    array = np.array(image, dtype=np.uint8)

    shape = array.shape

    encrypted = array.reshape(-1)

    size = len(encrypted)

    permutation, key_stream = generate_random_data(
        key, size
    )

    shuffled = np.bitwise_xor(
        encrypted, key_stream
    )

    decrypted = np.empty_like(shuffled)

    decrypted[permutation] = shuffled

    return decrypted.reshape(shape)