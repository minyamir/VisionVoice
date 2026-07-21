import re


class TextProcessor:
    """
    Cleans OCR output before speech.
    """


    def __init__(self):

        self.last_text = ""


    def process(self, results):

        if not results:
            return ""


        cleaned_words = []


        for item in results:

            text = item["text"]
            confidence = item["confidence"]


            # Remove low confidence results
            if confidence < 0.5:
                continue


            # Remove very short noise
            if len(text.strip()) <= 1:
                continue


            cleaned_words.append(text)



        if not cleaned_words:
            return ""


        sentence = " ".join(cleaned_words)


        # Remove strange characters
        sentence = re.sub(
            r"[^a-zA-Z0-9 .,!?'-]",
            "",
            sentence
        )


        # Remove extra spaces
        sentence = re.sub(
            r"\s+",
            " ",
            sentence
        ).strip()



        # Avoid repeating same sentence
        if sentence == self.last_text:
            return ""


        self.last_text = sentence


        return sentence



text_processor = TextProcessor()