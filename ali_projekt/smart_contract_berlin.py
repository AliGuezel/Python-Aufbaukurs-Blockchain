class SmartContract:

    # ohne Konstruktor bzw. OHNE Eigenschaften
    # NUR mit Methode, um "intelligenten" Vertrag einzusetzen bzw. anzuwenden
    # an offene Transaktionen bevor diese in den Mempool abgelegt werden
    # in Rücksprache mit vorherigen Transaktionen der Blockchain

    def apply(self, current_accident, blocks):

        print("apply!")

        for block in blocks: # jeden Block der Blockchain durchlaufen

            for accident in block.accidents: # jede einzelne Unfall eines jew. Blocks

                # Check ob die Insurance Card Id bereits vorhanden in vorherigen Unfälle
                if current_accident.insurance_card_id == accident.insurance_card_id:

                    print("versicherungskarten_id bereits bekannt")

                    # Anzahl der Verstöße wird um 1 erhöht
                    current_accident.number_of_findings += 1

                    # weiterer Check, ob Versicherungskarte entzogen werden soll
                    # hier: mehr 1 Verstoß: Versicherungskarte weg!
                    if current_accident.number_of_findings > 1:

                        current_accident.is_insurance_card_suspended = True
                        print("Versichertenkarte entzogen")

                    