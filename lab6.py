import csv
import copy

myVehicle = {
    "vin": "<vazio>",
    "make": "<vazio>",
    "model": "<vazio>",
    "year": 0,
    "range": 0,
    "topSpeed": 0,
    "zeroSixty": 0.0,
    "mileage": 0
}

for key, value in myVehicle.items():
    print("{} : {}".format(key, value))

myInventoryList = []

with open('car_fleet.csv', newline='') as csvFile:
    csvReader = csv.reader(csvFile, delimiter=',')
    lineCount = 0
    for row in csvReader:
        if lineCount == 0:
            print(f'Nomes das colunas: {", ".join(row)}')
            lineCount += 1
        else:
            print(f'vin: {row[0]} marca: {row[1]}, modelo: {row[2]}, ano: {row[3]}, alcance: {row[4]}, velocidadeMáxima: {row[5]}, zeroSessenta: {row[6]}, quilometragem: {row[7]}')

            currentVehicle = copy.deepcopy(myVehicle)
            currentVehicle["vin"] = row[0]
            currentVehicle["make"] = row[1]
            currentVehicle["model"] = row[2]

            try:
                currentVehicle["year"] = int(row[3]) if row[3] else 0
            except ValueError:
                currentVehicle["year"] = 0

            try:
                currentVehicle["range"] = int(row[4]) if row[4] else 0
            except ValueError:
                currentVehicle["range"] = 0

            try:
                currentVehicle["topSpeed"] = int(row[5]) if row[5] else 0
            except ValueError:
                currentVehicle["topSpeed"] = 0

            try:
                currentVehicle["zeroSixty"] = float(row[6]) if row[6] else 0.0
            except ValueError:
                currentVehicle["zeroSixty"] = 0.0

            try:
                currentVehicle["mileage"] = int(row[7]) if row[7] else 0
            except ValueError:
                currentVehicle["mileage"] = 0

            myInventoryList.append(currentVehicle)
            lineCount += 1

    print(f'{lineCount} linhas processadas.')

for myCarProperties in myInventoryList:
    for key, value in myCarProperties.items():
        print("{} : {}".format(key, value))
    print("-----")
