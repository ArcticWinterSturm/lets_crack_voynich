"""
The decryption battery (README.md beside this file): a reading of the wheel (places of row 2 by words and sections)
scored by a cascade of tests, each on the top-k of the one before.

    from box.battery import decrypt
    reading = decrypt.Reading(sections)              # section -> word -> places (0..16) or None (a slip)
    per_language = decrypt.languages(reading)        # A: log-likelihood ratio per language, 17 classes
    solved = decrypt.solve(reading)                  # B: free substitution place -> Latin letter
    result = decrypt.run(reading)                    # every test against its null, a box.result.Result
"""
