import requests, time, random
URL = "http://localhost:8000/tasks/"
for i in range(30):
    if random.random() < 0.4:
        # create
        requests.post(URL, json={"title": f"task-{i}"})
    else:
        requests.get(URL)
    time.sleep(0.2)
print("done")
