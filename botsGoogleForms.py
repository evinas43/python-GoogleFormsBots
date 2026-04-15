import requests
import random
import time

url = "https://docs.google.com/forms/d/e/1FAIpQLSc0IiQjtB_58tUzFi6_O9TYt7wf_ZYQl_Y-cBuihgaI0oROXQ"

sex = ["Home", "Dona"]
edad = ["<18", "18-20", "21-25", "26-30", ">30"]
# usa_perfume = ["Sí", "No"]
frecuencia = ["Cada dia", "Diversos cops per setmana", "Ocasionalment", "Gairebé mai"]

situaciones = ["Dia a dia", "Sortir / Festa", "Esdeveniments", "Cites", "Gym", "Classes"]
motivos = ["Olor agradable", "Imatge personal", "Agradar als altres", "Moda / tendències", "Higiene personal"]

num_perfumes = ["0", "1-2", "3-5", ">5"]
dinero = ["<50€", "50–100€", "100–200€", ">200€"]
redes = ["Sí", "No"]
valora = ["Olor", "Preu", "Marca", "Estètica de l'ampolla", "Recomanacions", "Opinions externes"]
usa_perfumes = ["Sí", "No"]

for i in range(126):

    data = {
        "entry.593258247": random.choice(sex),
        "entry.1983654786": random.choice(edad),
        "entry.1486002662": random.choice(usa_perfumes),
        "entry.891262143": random.choice(frecuencia),
        "entry.1297398278": random.choice(num_perfumes),
        "entry.1589490978": random.choice(dinero),
        "entry.693119893": random.choice(redes),
        "entry.2059958495": random.choice(valora),
        "entry.2133613308": str(random.randint(1,5)),
    }

    # MULTI SELECT (elige varios)
    data["entry.791439128"] = random.sample(situaciones, k=random.randint(1,3))
    data["entry.1997347645"] = random.sample(motivos, k=random.randint(1,2))

    requests.post(url+"/formResponse", data=data)

    print(f"Enviada {i+1}")
    time.sleep(random.uniform(0.5, 1)) 