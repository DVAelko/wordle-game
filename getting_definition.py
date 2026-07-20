import requests
def get_definition(word):
    response = requests.get(
        f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}",
        timeout=10,
        # verify=False
    )
    if response.status_code == 200:
        data = response.json()
        definition = data[0]["meanings"][0]["definitions"][0]["definition"]
        print(definition)
        return definition
    else:
        print(f"No definition found, word was {word}")