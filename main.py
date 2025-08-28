import requests

def trivia_fetch(num):
    # Agrega ?json=true para pedir a la API una respuesta en formato JSON
    url = f"http://numbersapi.com/{num}/trivia?json=true"
    response = requests.get(url)
    
    # Revisa si la petición fue exitosa (código de estado HTTP 200)
    if response.status_code == 200:
        # Usa .json() para convertir la respuesta JSON en un diccionario de Python
        return response.json()
    else:
        # Devuelve un diccionario de error si la petición falla
        return {"error": "Petición fallida", "status_code": response.status_code}


def main():
    print("Hello learners!")
    
if __name__ == "__main__":
    main()