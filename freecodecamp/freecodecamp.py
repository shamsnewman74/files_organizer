 # CAESAR CYPHER
# The Caesar cipher is a simple encryption technique where 
# each letter in the plaintext is shifted a certain 
# number of places down the alphabet. 
# For example, with a shift of 3, 'A' would be 
# replaced by 'D', 'B' would become 'E', and so on. 
# The cipher wraps around the end of the alphabet, so 'Z' would become 'C'.

def caesar(text, shift, encrypt=True):
    if not isinstance(shift, int):
        return 'Shift must be an integer value.'
    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    if not encrypt:
        shift = - shift
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text
def encrypt(text, shift):
    return caesar(text, shift)
def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)
encrypted_text = "Pbhentr vf sbhaq va hayvxryl cynprf."
print(encrypted_text)
decrypted_text = decrypt(encrypted_text, "")
print(decrypted_text)
