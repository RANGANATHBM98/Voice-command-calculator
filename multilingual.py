import re


LANGUAGE_LOCALES = {
    "en": "en-US",
    "hi": "hi-IN",
    "kn": "kn-IN",
}

_NUMBER_TOKEN = re.compile(
    r"-?\d+(?:\.\d+)?|[A-Za-z]+|[\u0900-\u097f]+|[\u0c80-\u0cff]+|[^\s]",
    re.UNICODE,
)

_ENGLISH_NUMBERS = {
    "zero": 0, "oh": 0,
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
    "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
    "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40,
    "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80,
    "ninety": 90,
}

_HINDI_NUMBER_WORDS = (
    "शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह "
    "पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस तेईस चौबीस पच्चीस "
    "छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस "
    "छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस चवालीस "
    "पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास इक्यावन बावन तिरपन "
    "चौवन पचपन छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ तिरसठ चौंसठ "
    "पैंसठ छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर "
    "चौहत्तर पचहत्तर छिहत्तर सतहत्तर अठहत्तर उन्नासी अस्सी इक्यासी "
    "बयासी तिरासी चौरासी पचासी छियासी सत्तासी अट्ठासी नवासी नब्बे "
    "इक्यानवे बानवे तिरानवे चौरानवे पंचानवे छियानवे सत्तानवे अट्ठानवे "
    "निन्यानवे"
).split()

_KANNADA_UNITS = [
    "", "ಒಂದು", "ಎರಡು", "ಮೂರು", "ನಾಲ್ಕು", "ಐದು", "ಆರು", "ಏಳು", "ಎಂಟು", "ಒಂಬತ್ತು",
]
_KANNADA_NUMBERS = {
    "ಶೂನ್ಯ": 0,
    "ಸೊನ್ನೆ": 0,
    **{word: value for value, word in enumerate(_KANNADA_UNITS) if word},
}
_KANNADA_NUMBERS.update({
    "ಹತ್ತು": 10, "ಹನ್ನೊಂದು": 11, "ಹನ್ನೆರಡು": 12, "ಹದಿಮೂರು": 13,
    "ಹದಿನಾಲ್ಕು": 14, "ಹದಿನೈದು": 15, "ಹದಿನಾರು": 16, "ಹದಿನೇಳು": 17,
    "ಹದಿನೆಂಟು": 18, "ಹತ್ತೊಂಬತ್ತು": 19,
})
_KANNADA_TENS = {
    20: ("ಇಪ್ಪತ್ತು", "ಇಪ್ಪತ್ತ"),
    30: ("ಮೂವತ್ತು", "ಮೂವತ್ತ"),
    40: ("ನಲವತ್ತು", "ನಲವತ್ತ"),
    50: ("ಐವತ್ತು", "ಐವತ್ತ"),
    60: ("ಅರವತ್ತು", "ಅರವತ್ತ"),
    70: ("ಎಪ್ಪತ್ತು", "ಎಪ್ಪತ್ತ"),
    80: ("ಎಂಬತ್ತು", "ಎಂಬತ್ತ"),
    90: ("ತೊಂಬತ್ತು", "ತೊಂಬತ್ತ"),
}
_KANNADA_COMPOUND_UNITS = {
    1: "ೊಂದು", 2: "ೆರಡು", 3: "ಮೂರು", 4: "ನಾಲ್ಕು", 5: "ೈದು",
    6: "ಾರು", 7: "ೆಳು", 8: "ೆಂಟು", 9: "ೊಂಬತ್ತು",
}
for _value, (_word, _stem) in _KANNADA_TENS.items():
    _KANNADA_NUMBERS[_word] = _value
    for _unit in range(1, 10):
        _KANNADA_NUMBERS[_stem + _KANNADA_COMPOUND_UNITS[_unit]] = _value + _unit

_NUMBER_WORDS = {
    "en": _ENGLISH_NUMBERS,
    "hi": {word: value for value, word in enumerate(_HINDI_NUMBER_WORDS)},
    "kn": _KANNADA_NUMBERS,
}
_NUMBER_WORDS["hi"].update({
    "पांच": 5,
    "जीरो": 0,
    "शून्य": 0,
})

_SCALES = {
    "en": {
        "hundred": 100, "thousand": 1_000, "lakh": 100_000, "lac": 100_000,
        "million": 1_000_000, "crore": 10_000_000, "billion": 1_000_000_000,
        "arab": 1_000_000_000, "trillion": 1_000_000_000_000,
        "kharab": 100_000_000_000,
    },
    "hi": {
        "सौ": 100, "हज़ार": 1_000, "हजार": 1_000, "लाख": 100_000,
        "करोड़": 10_000_000, "करोड": 10_000_000, "अरब": 1_000_000_000,
        "खरब": 100_000_000_000,
    },
    "kn": {
        "ನೂರು": 100, "ಸಾವಿರ": 1_000, "ಲಕ್ಷ": 100_000,
        "ಕೋಟಿ": 10_000_000, "ಅರಬ": 1_000_000_000,
        "ಖರಬ್": 100_000_000_000,
    },
}

_DECIMAL_WORDS = {
    "en": {"point", "decimal"},
    "hi": {"दशमलव", "पॉइंट", "बिंदु"},
    "kn": {"ದಶಮಾಂಶ", "ಪಾಯಿಂಟ್", "ಬಿಂದು"},
}
_NEGATIVE_WORDS = {
    "en": {"negative"},
    "hi": {"ऋणात्मक", "ऋण"},
    "kn": {"ಋಣಾತ್ಮಕ", "ಋಣ"},
}
_NUMBER_CONNECTORS = {
    "en": {"and"},
    "hi": {"और"},
    "kn": {"ಮತ್ತು"},
}
_KANNADA_SUFFIXES = ("ರಲ್ಲಿ", "ರಿಂದ", "ನ್ನು", "ಕ್ಕೆ", "ರ", "ನ")

_ALIASES = {
    "hi": {
        "वर्गमूल": "square root", "वर्ग मूल": "square root",
        "घनमूल": "cube root", "घन मूल": "cube root",
        "फैक्टोरियल": "factorial", "लॉगरिदम": "log of", "लघुगणक": "log of",
        "कोसाइन": "cos", "कॉसाइन": "cos", "साइन": "sin",
        "टैंजेंट": "tan", "टैन": "tan",
        "गुणा करो": "multiply", "गुणा करें": "multiply", "गुणा": "multiply",
        "भाग करो": "divide", "भाग करें": "divide", "भाग": "divide",
        "जोड़ो": "plus", "जोड़ें": "plus", "जोड़": "plus", "जमा": "plus",
        "प्लस": "plus",
        "घटाओ": "minus", "घटाएं": "minus", "घटाएँ": "minus", "घटा": "minus",
        "माइनस": "minus",
        "घात": "power", "पावर": "power", "वर्ग": "square", "घन": "cube of",
    },
    "kn": {
        "ವರ್ಗಮೂಲ": "square root", "ವರ್ಗ ಮೂಲ": "square root",
        "ಘನಮೂಲ": "cube root", "ಘನ ಮೂಲ": "cube root",
        "ಅಪವರ್ತನ": "factorial", "ಫ್ಯಾಕ್ಟೋರಿಯಲ್": "factorial",
        "ಲಾಗರಿಥಮ್": "log of", "ಲಾಗರಿದಮ್": "log of",
        "ಕೋಸೈನ್": "cos", "ಕಾಸೈನ್": "cos", "ಸೈನ್": "sin",
        "ಟ್ಯಾಂಜೆಂಟ್": "tan", "ಟ್ಯಾನ್": "tan",
        "ಗುಣಾಕಾರ": "multiply", "ಗುಣಿಸು": "multiply", "ಗುಣಿಸಿ": "multiply",
        "ಭಾಗಾಕಾರ": "divide", "ಭಾಗಿಸು": "divide", "ಭಾಗಿಸಿ": "divide",
        "ಸೇರಿಸು": "plus", "ಸೇರಿಸಿ": "plus", "ಕೂಡಿಸು": "plus",
        "ಕೂಡಿ": "plus", "ಪ್ಲಸ್": "plus",
        "ಕಳೆಯಿರಿ": "minus", "ಕಳೆಯು": "minus", "ಕಳೆ": "minus",
        "ಮೈನಸ್": "minus",
        "ಘಾತ": "power", "ಪವರ್": "power", "ವರ್ಗ": "square", "ಘನ": "cube of",
    },
}

_DIGIT_TRANSLATION = str.maketrans(
    "०१२३४५६७८९೦೧೨೩೪೫೬೭೮೯",
    "01234567890123456789",
)


def _number_word_value(token, language):
    numbers = _NUMBER_WORDS[language]
    if token in numbers:
        return numbers[token], False

    if language == "kn":
        for suffix in _KANNADA_SUFFIXES:
            if token.endswith(suffix):
                stem = token[:-len(suffix)]
                for candidate in (stem, stem + "ು"):
                    if candidate in numbers:
                        return numbers[candidate], True
    return None


def _classify_number_token(token, language):
    if re.fullmatch(r"-?\d+(?:\.\d+)?", token):
        return "value", float(token) if "." in token else int(token), False

    word_value = _number_word_value(token, language)
    if word_value is not None:
        return "value", word_value[0], word_value[1]
    if token in _SCALES[language]:
        return "scale", _SCALES[language][token], False
    if token in _DECIMAL_WORDS[language]:
        return "decimal", None, False
    if token in _NEGATIVE_WORDS[language]:
        return "negative", None, False
    return None


def _parse_integer_terms(terms):
    total = 0
    current = 0
    for kind, value, _inflected in terms:
        if kind == "value":
            current += value
        elif value == 100:
            current = (current or 1) * 100
        else:
            total += (current or 1) * value
            current = 0
    return total + current


def _parse_group_with_decimal(group):
    decimal_index = next(
        (index for index, term in enumerate(group) if term[0] == "decimal"),
        None,
    )
    negative = any(term[0] == "negative" for term in group)
    if decimal_index is None:
        value = _parse_integer_terms(
            [term for term in group if term[0] not in {"negative", "decimal"}]
        )
        return -value if negative else value

    integer_part = _parse_integer_terms(
        [term for term in group[:decimal_index] if term[0] != "negative"]
    )
    fractional_terms = [
        term for term in group[decimal_index + 1:] if term[0] not in {"negative", "decimal"}
    ]
    if not fractional_terms:
        return None
    if len(fractional_terms) > 1 and fractional_terms[0][0] == "value" and fractional_terms[0][1] == 0:
        fractional = "".join(str(int(term[1])) for term in fractional_terms)
    else:
        fractional = str(_parse_integer_terms(fractional_terms))
    result = f"{integer_part}.{fractional}"
    return f"-{result}" if negative else result


def _normalize_number_words(command, language):
    tokens = _NUMBER_TOKEN.findall(command)
    normalized = []
    index = 0
    while index < len(tokens):
        first_term = _classify_number_token(tokens[index], language)
        if first_term is None:
            normalized.append(tokens[index])
            index += 1
            continue

        group = [first_term]
        index += 1
        while index < len(tokens) and not group[-1][2]:
            term = _classify_number_token(tokens[index], language)
            if (
                term is None
                and tokens[index] in _NUMBER_CONNECTORS[language]
                and any(item[0] == "scale" for item in group)
                and index + 1 < len(tokens)
            ):
                next_term = _classify_number_token(tokens[index + 1], language)
                if next_term is not None and next_term[0] == "value":
                    index += 1
                    term = next_term
            if term is None:
                break
            group.append(term)
            index += 1
            if term[2]:
                break

        value = _parse_group_with_decimal(group)
        normalized.append(str(value) if value is not None else " ".join(tokens[index - len(group):index]))

    return " ".join(normalized)


def normalize_command(command, language):
    if language not in LANGUAGE_LOCALES:
        raise ValueError(f"Unsupported language: {language}")

    command = command.lower().translate(_DIGIT_TRANSLATION)
    command = re.sub(r"(?<=\d),(?=\d)", "", command)
    command = re.sub(r"(?<=[a-z])-(?=[a-z])", " ", command)
    command = _normalize_number_words(command, language)

    if language in _ALIASES:
        for phrase, replacement in sorted(
            _ALIASES[language].items(), key=lambda item: len(item[0]), reverse=True
        ):
            pattern = re.compile(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)")
            command = pattern.sub(replacement, command)

    return command


_RESPONSE_LABELS = {
    "hi": {
        "Total is: ": "कुल योग है: ",
        "Product is: ": "गुणनफल है: ",
        "Square root is: ": "वर्गमूल है: ",
        "Square is: ": "वर्ग है: ",
        "Cube is ": "घन है: ",
        "Cube root is: ": "घनमूल है: ",
        "Factorial is: ": "फैक्टोरियल है: ",
        "Sine value is: ": "साइन का मान है: ",
        "Cos value is: ": "कोसाइन का मान है: ",
        "Tan value is: ": "टैन का मान है: ",
        "Result is: ": "परिणाम है: ",
        "Result is ": "परिणाम है: ",
        "Command not recognized": "कमांड समझ नहीं आया",
        "Please provide two numbers to divide.": "भाग देने के लिए दो संख्याएँ बोलें।",
        "Error: ": "त्रुटि: ",
    },
    "kn": {
        "Total is: ": "ಒಟ್ಟು ಮೊತ್ತ: ",
        "Product is: ": "ಗುಣಲಬ್ಧ: ",
        "Square root is: ": "ವರ್ಗಮೂಲ: ",
        "Square is: ": "ವರ್ಗ: ",
        "Cube is ": "ಘನ: ",
        "Cube root is: ": "ಘನಮೂಲ: ",
        "Factorial is: ": "ಫ್ಯಾಕ್ಟೋರಿಯಲ್: ",
        "Sine value is: ": "ಸೈನ್ ಮೌಲ್ಯ: ",
        "Cos value is: ": "ಕೋಸೈನ್ ಮೌಲ್ಯ: ",
        "Tan value is: ": "ಟ್ಯಾನ್ ಮೌಲ್ಯ: ",
        "Result is: ": "ಫಲಿತಾಂಶ: ",
        "Result is ": "ಫಲಿತಾಂಶ: ",
        "Command not recognized": "ಆಜ್ಞೆ ಅರ್ಥವಾಗಲಿಲ್ಲ",
        "Please provide two numbers to divide.": "ಭಾಗಿಸಲು ಎರಡು ಸಂಖ್ಯೆಗಳನ್ನು ಹೇಳಿ.",
        "Error: ": "ದೋಷ: ",
    },
}


def localize_response(response, language):
    if language == "en":
        return response

    if response.startswith("Log of "):
        match = re.fullmatch(r"Log of (.+?) base (.+?) is: (.+)", response)
        if match:
            number, base, result = match.groups()
            if language == "hi":
                return f"{number} का आधार {base} वाला लॉग है: {result}"
            return f"{number} ಆಧಾರ {base} ರ ಲಾಗ್: {result}"

    labels = _RESPONSE_LABELS[language]
    for prefix, translated in sorted(labels.items(), key=lambda item: len(item[0]), reverse=True):
        if response.startswith(prefix):
            return translated + response[len(prefix):]
    if response.startswith("Error in evaluating expression: "):
        if language == "hi":
            return "अभिव्यक्ति की गणना में त्रुटि: " + response[len("Error in evaluating expression: "):]
        return "ಗಣಿತ ಅಭಿವ್ಯಕ್ತಿಯಲ್ಲಿ ದೋಷ: " + response[len("Error in evaluating expression: "):]
    return response
