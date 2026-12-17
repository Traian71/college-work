# Văzduh: comenzi scurte pentru macOS / Linux (make e în Xcode Command Line Tools, ca și git)
.PHONY: run demo setup date date-demo verifica curata

run:            ## pornește tot: server + simulatoare + browser
	bash porneste.sh

demo:           ## la fel, dar cu date sintetice (fără internet)
	bash porneste.sh --sursa demo

setup:          ## doar instalează Python 3.12 și dependențele în .venv
	uv sync

date:           ## descarcă din nou datele reale (Sensor.Community + Open-Meteo, 8 zile)
	uv run python pregatire_date.py --sursa reale --zile 8

date-demo:      ## refă setul de date sintetic
	uv run python pregatire_date.py --sursa demo --zile 8

verifica:       ## cu aplicația pornită: arată dacă datele de la senzori curg
	uv run python porneste.py --verifica

curata:         ## șterge baza de date și jurnalele (setul de date rămâne)
	rm -f date/vazduh.db date/vazduh.db-wal date/vazduh.db-shm
	rm -rf date/jurnal
