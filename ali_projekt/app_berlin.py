# Spielwiese für smart contracts - am Beispiel einer Berlin-Blockchain
# Bsp.: Versicherungskarten-Entzug wenn abgelaufen ist.


# Module
from node import Node
from account import Account
from block import Block

from accident_berlin import Accident           # accident = Unfall
from smart_contract_berlin import SmartContract

from hashlib import sha256 # für die Verschlüsselung von Versicherungskarten ID

import random

# Blockchain erzeugen
blockchain = []

# Genesis-Block
blockchain.append(Block(0, [], "0000000000", "3fa8a90ec59766fb5abd788313751a858455ce3b9fd70e3955557be28075356c"))

# offene accidents (Mempool)
accidents = []

# Zugriff auf Smart Contract erlauben
smart_contract = SmartContract()

# Peter ist Krank
# Befunds-Daten (werden vom Notarzt eingetragen): versicherungskarten_id, findings_type, findings_date
# dabei die Versicherungskarten ID hier aus Datenschutzgründen verschlüsseln
insurance_card_id = sha256("Peter3442".encode("utf-8")).hexdigest()     # Insurance-card = Versicherungskarte
print(insurance_card_id)
findings_type = "Arterielle Hypertonie"            # findingstype = Befundstyp
findings_date = "22. Mai 2023 09:52"

accident1 = Accident(insurance_card_id, findings_type, findings_date) # eine noch offene Befunde
print(accident1.__dict__) # Befundsdaten VOR dem apply()
# jetzt den smart contract an die offene Befunde anwenden
smart_contract.apply(accident1, blockchain)
print(accident1.__dict__) # Befundsdaten NACH dem apply()

accidents.append(accident1)

# neuen Block erzeugen
blockchain.append(Block(len(blockchain), accidents, blockchain[-1].hash, "211d0bb8cf4f5b5202c2a9b7996e483898644aa24714b1e10edd80a54ba4b560"))

# Mempool leeren
accidents = []

# weiterer Befunde von Peter (hat Atemnot)
insurance_card_id = sha256("Peter3442".encode("utf-8")).hexdigest()
findings_type = "Schlaganfall"
findings_date = "25. Mai 2023 12:27"

accident1 = Accident(insurance_card_id, findings_type, findings_date) # eine noch offene Befund
print(accident1.__dict__) # Befundsdaten VOR dem apply()
# jetzt den smart contract an die offene Befund anwenden
smart_contract.apply(accident1, blockchain)
print(accident1.__dict__) # Befundsdaten NACH dem apply()
print()

# ein Befund von Stefan8596(Nieren versagen)
insurance_card_id = sha256("Stefan8596".encode("utf-8")).hexdigest()
findings_type = "Nieren versagen"
findings_date = "22. Mai 2023 09:52"
accident2 = Accident(insurance_card_id, findings_type, findings_date)
print(accident2.__dict__) # Befundsdaten VOR dem apply()
# jetzt den smart contract an die offene Befund anwenden
smart_contract.apply(accident2, blockchain)
print(accident2.__dict__) # Befundsdaten NACH dem apply()

# Befunde in den Mempool befördern
accidents.append(accident1)
accidents.append(accident2)

# neuen Block erzeugen
blockchain.append(Block(len(blockchain), accidents, blockchain[-1].hash, "311e0bb8cf4f5b5202c2a9b7996e483898644aa24714b1e10edd80a54ba4b560"))
# Mempool leeren
accidents = []

# Blockchain auflisten
print("Anzahl der Blöcke:", len(blockchain))
print("Alle Blöcke mit jew. accidents:")
for block in blockchain:
    print("Index:", block.index)
    print("Hash:", block.hash)
    print("Prev Hash:", block.previous_hash)
    print()
    print("accidents:")
    for accident in block.accidents:
        print( accident.__dict__) # alle Eigenschaften und Werte des Objekts direkt einsehen
        print()



# Alle Patienten OHNE gültige Versicherungskarte ermitteln und ausgeben
print()
print("OHNE gültige Versicherungskarten:")
for block in blockchain:
    for accident in block.accidents:
        if accident.is_insurance_card_suspended:
            print("ID:", accident.insurance_card_id)
            print()

# 2) Suche nach einer ganz bestimmten Versicherungskarten-ID
search_item = "Peter3442"
for block in blockchain:
    for accident in block.accidents:
        if sha256(search_item.encode("utf-8")).hexdigest() in accident.insurance_card_id:
            print("Eintrag zu:", search_item)
            print("Befund:", accident.findings_type)
            print("Datum:", accident.findings_date)
            print()