import unicodedata
import string

def normalizar_texto(texto):
    texto = unicodedata.normalize('NFD', texto)
    texto = texto.encode('ascii', 'ignore').decode('utf-8')
    texto = ''.join(c for c in texto if c.isalnum())
    return texto.lower()

def eh_palindromo(texto):
    texto_normalizado = normalizar_texto(texto)
    return texto_normalizado == texto_normalizado[::-1]

frase = input("Digte sua frase:")

if eh_palindromo(frase):
    print("Sim")
else:
    print("Não")