import numpy as np
import hashlib


def generate_random_data(key, size):

    digest = hashlib.sha256(key.encode()).digest()

    seed = int.from_bytes(digest[:16], "big")

    rng = np.random.default_rng(seed)

    permutation = rng.permutation(size)

    key_stream = rng.integers(
        0, 256, size=size, dtype=np.uint8
    )

    return permutation, key_stream


def encrypt_image(image, key):

    array = np.array(image, dtype=np.uint8)

    shape = array.shape

    pixels = array.reshape(-1)

    size = len(pixels)

    permutation, key_stream = generate_random_data(
        key, size
    )

    shuffled = pixels[permutation]

    encrypted = np.bitwise_xor(
        shuffled, key_stream
    )

    return encrypted.reshape(shape)