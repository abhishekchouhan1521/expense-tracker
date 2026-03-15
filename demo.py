import time
def lyrics_generator(lyrics, word_delay=0.3, line_delay=0.8, special_delays=None):
    if special_delays is None:
        special_delays = {}
    for phrase in lyrics:
        for word in phrase:
            print(word, end=" ", flush=True)
            delay = special_delays.get(word.strip(), word_delay)
            time.sleep(delay)
        print()  
        time.sleep(line_delay)

if __name__ == "__main__":
    lyrics = [
    ["Sadde", "dil", "te", "rang", "barsa"],
    ["Rang", "de", "sadde", "dil", "da", "ae", "purja"],
    ["Meri", "baahon", "se", "lipat", "ghulja"],
    ["Saddi", "sahaan", "di", "dor", "nu", "uljhaaaaaaaaaaaaaa"],
    ["Nazraana,", "tera", "hona"],
    ["Tera", "hoke", "mainu", "khona"],
    ["Kinara", "tu", "main", "safina"],
    ["Tenu", "paake", "hi", "paar", "lageeeeeeeeeeeeee"]
    ]

    special_words = {
        "Meri": 0.6,
        "uljhaaaaaaaaaaaaaa": 1.8,
        "Tera": 0.5,  
        "hoke": 0.5,           
        "Nazraana,": 1.5,  
        "mainu": 0.5, 
        "khona": 0.6,   
        "tu": 0.5,
        "safina": 0.8,
        "lageeeeeeeeeeeeee": 1.7,
    }

    lyrics_generator(lyrics, 0.3, 0.4, special_delays = special_words)
