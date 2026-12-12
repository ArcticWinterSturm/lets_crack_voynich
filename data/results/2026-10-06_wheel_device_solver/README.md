# 2026-10-06 wheel_device_solver

```toml
jmeno = "wheel_device_solver"
datum = 2026-10-06
datum_zdroj = "git: commit 5e3c3a8e, which added the oldest file"
rodina = ""
co = "Can the device be cracked from its own output? (first cracker)"
otazka = "Can the wheel device be broken from its own output? (RemoteFox, 6 Oct 2026)"
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "the same text with the rests dealt anew among the places of the text (the breaker must find no order there), and a breaker with a wrong rule of turning (the row read backwards)."
skript = "scripts/archive/wheel_device_solver.py"
skripty = ["scripts/archive/wheel_device_solver.py"]
commit = "5e3c3a8e"
verdikt = "nerozlouskl"
vysledek = "did not crack it. A cracker that gets only the written lines and places the remainders on the wheel by frequencies did not crack the device with step 2: the linkage after \"decryption\" is the same as before it (Latin, syllable, wheels full 208 → 190 thousandths of a bit) and it reads correctly 2 to 13 % of the text (6 %, 2 %, 3 %, 13 %, 7 %, 6 % in six variants). The error is in the measure: the true wheel gives 8.005 bit, the false one found 7.91, so the false one is \"better\" than the truth; per remainder there is a median of 9 turns and 55 % is seen only once. The check on shuffled text is clean (2 to 10 thousandths of a bit). Frequencies alone do not determine the wheel, it has to be searched by word linkage (1,067 against 208). · I41: The first cracker (places words on the wheel so that the units of the text collide into the least frequent) does not crack the device from its own output (linkage of neighbouring units, thousandths of a bit above a random pairing (plaintext / words without start / after the cracker; read correctly): Latin syllable full 1,067 / 208 / 190; 6 %. Quarter unknown 202; 2 %. Wrong rule of turning 204; 3 %. Wheels few 1,067 / 277 / 280; 13 %. Word 207 / 31 / 23; 7 %. Italian 850 / 175 / 135; 6 %)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Can the device be cracked from its own output? (first cracker); docs/fakta/fakta.toml I41"
fakta = ["I41"]
soubory = ["wheel_device_solver_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Can the device be cracked from its own output? (first cracker)

Header filled in by machine when the data were moved (29 Oct 2026, phase D1): question, measure, null and check from the docstring of the script, result and verdict from the FACT lines and the write-ups of experiments that name the files, date and commit from git.

Files: [wheel_device_solver_run.txt](wheel_device_solver_run.txt).
