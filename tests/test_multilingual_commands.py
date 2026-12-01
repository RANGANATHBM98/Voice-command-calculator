import unittest

from app import app, process_command


class MultilingualCommandTests(unittest.TestCase):
    def test_hindi_sample_commands(self):
        cases = (
            ("बारह और आठ जोड़ो", "कुल योग है: 20"),
            ("बारह में से पाँच घटाओ", "परिणाम है: 7"),
            ("छह और सात का गुणा करो", "गुणनफल है: 42"),
            ("बीस को चार से भाग करो", "परिणाम है: 5"),
            ("इक्यासी का वर्गमूल निकालो", "वर्गमूल है: 9"),
            ("दो की घात पाँच निकालो", "परिणाम है: 32"),
            ("पाँच का फैक्टोरियल निकालो", "फैक्टोरियल है: 120"),
            ("तीस डिग्री का साइन निकालो", "साइन का मान है: 0.5"),
            ("साठ डिग्री का कोसाइन निकालो", "कोसाइन का मान है: 0.5"),
            ("पैंतालीस डिग्री का टैन निकालो", "टैन का मान है: 1.0"),
            ("आठ का आधार दो लॉगरिदम निकालो", "8 का आधार 2 वाला लॉग है: 3.0"),
            ("आठ दशमलव पाँच का आधार दो लॉगरिदम निकालो", "8.5 का आधार 2 वाला लॉग है: 3.087"),
        )
        for command, expected in cases:
            with self.subTest(command=command):
                self.assertEqual(process_command(command, "hi"), expected)

    def test_kannada_sample_commands(self):
        cases = (
            ("ಹನ್ನೆರಡು ಮತ್ತು ಎಂಟನ್ನು ಕೂಡಿಸು", "ಒಟ್ಟು ಮೊತ್ತ: 20"),
            ("ಹನ್ನೆರಡರಲ್ಲಿ ಐದನ್ನು ಕಳೆಯಿರಿ", "ಫಲಿತಾಂಶ: 7"),
            ("ಆರು ಮತ್ತು ಏಳನ್ನು ಗುಣಿಸು", "ಗುಣಲಬ್ಧ: 42"),
            ("ಇಪ್ಪತ್ತನ್ನು ನಾಲ್ಕರಿಂದ ಭಾಗಿಸು", "ಫಲಿತಾಂಶ: 5"),
            ("ಎಂಬತ್ತೊಂದರ ವರ್ಗಮೂಲ ಕಂಡುಹಿಡಿ", "ವರ್ಗಮೂಲ: 9"),
            ("ಎರಡರ ಘಾತ ಐದು ಕಂಡುಹಿಡಿ", "ಫಲಿತಾಂಶ: 32"),
            ("ಐದರ ಅಪವರ್ತನ ಕಂಡುಹಿಡಿ", "ಫ್ಯಾಕ್ಟೋರಿಯಲ್: 120"),
            ("ಮೂವತ್ತು ಡಿಗ್ರಿಯ ಸೈನ್ ಕಂಡುಹಿಡಿ", "ಸೈನ್ ಮೌಲ್ಯ: 0.5"),
            ("ಅರವತ್ತು ಡಿಗ್ರಿಯ ಕೋಸೈನ್ ಕಂಡುಹಿಡಿ", "ಕೋಸೈನ್ ಮೌಲ್ಯ: 0.5"),
            ("ನಲವತ್ತೈದು ಡಿಗ್ರಿಯ ಟ್ಯಾಂಜೆಂಟ್ ಕಂಡುಹಿಡಿ", "ಟ್ಯಾನ್ ಮೌಲ್ಯ: 1.0"),
            ("ಎಂಟರ ಬೇಸ್ ಎರಡು ಲಾಗರಿಥಮ್ ಕಂಡುಹಿಡಿ", "8 ಆಧಾರ 2 ರ ಲಾಗ್: 3.0"),
            ("ಎಂಟು ದಶಮಾಂಶ ಐದು ಬೇಸ್ ಎರಡು ಲಾಗರಿಥಮ್ ಕಂಡುಹಿಡಿ", "8.5 ಆಧಾರ 2 ರ ಲಾಗ್: 3.087"),
        )
        for command, expected in cases:
            with self.subTest(command=command):
                self.assertEqual(process_command(command, "kn"), expected)

    def test_spoken_digits_decimals_negatives_and_large_numbers(self):
        cases = (
            ("१२ जोड़ ८", "hi", "कुल योग है: 20"),
            ("१,२५,००,००० जोड़ो एक", "hi", "कुल योग है: 12500001"),
            ("तीन दशमलव पाँच जोड़ो दो", "hi", "कुल योग है: 5.5"),
            ("ऋणात्मक पच्चीस जोड़ पाँच", "hi", "कुल योग है: -20"),
            ("एक करोड़ पच्चीस लाख जोड़ो एक", "hi", "कुल योग है: 12500001"),
            ("दो अरब जोड़ो एक", "hi", "कुल योग है: 2000000001"),
            ("೧೨ ಸೇರಿಸಿ ೮", "kn", "ಒಟ್ಟು ಮೊತ್ತ: 20"),
            ("ಮೂರು ದಶಮಾಂಶ ಐದು ಸೇರಿಸಿ ಎರಡು", "kn", "ಒಟ್ಟು ಮೊತ್ತ: 5.5"),
            ("ಋಣಾತ್ಮಕ ಇಪ್ಪತ್ತೈದು ಸೇರಿಸಿ ಐದು", "kn", "ಒಟ್ಟು ಮೊತ್ತ: -20"),
            ("ಒಂದು ಕೋಟಿ ಇಪ್ಪತ್ತೈದು ಲಕ್ಷ ಸೇರಿಸು ಒಂದು", "kn", "ಒಟ್ಟು ಮೊತ್ತ: 12500001"),
            ("ಎರಡು ಅರಬ ಸೇರಿಸು ಒಂದು", "kn", "ಒಟ್ಟು ಮೊತ್ತ: 2000000001"),
            ("twelve plus eight", "en", "Total is: 20"),
            ("one hundred and five plus two", "en", "Total is: 107"),
        )
        for command, language, expected in cases:
            with self.subTest(command=command, language=language):
                self.assertEqual(process_command(command, language), expected)

    def test_process_endpoint_uses_selected_language(self):
        response = app.test_client().post(
            "/process",
            json={"command": "ಹನ್ನೆರಡು ಮತ್ತು ಎಂಟನ್ನು ಕೂಡಿಸು", "language": "kn"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["response"], "ಒಟ್ಟು ಮೊತ್ತ: 20")


if __name__ == "__main__":
    unittest.main()
