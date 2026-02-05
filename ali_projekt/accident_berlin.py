# Versicherungskarten ID, Verstoß, Datum

# versicherungskarten_id, findings_type,findings_date
# zusätzlich: Anzahl der bisherigen Verstöße, Versicherungskarte entzogen?
# number_of_findingss, is_versicherungskarte_suspended (Aufgabe vom Smart Contract diese Daten anzupassen)

class Accident:

    def __init__(self, insurance_card_id, findings_type, findings_date):

        self.insurance_card_id = insurance_card_id
        self.findings_type = findings_type
        self.findings_date = findings_date

        # zusätzlich:
        self.number_of_findings = 1 # Default
        self.is_insurance_card_suspended = False