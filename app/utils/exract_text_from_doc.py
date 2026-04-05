import pdfplumber
import logging


async def extract_text_from_document(document):
    try:
        text=""
        extract_text=""
        with pdfplumber.open(document) as pdf:
            for page in pdf.pages:
                extract_text+=page.extract_text()
                if extract_text:
                    text+=extract_text + "\n"
        return text
    except Exception as e:
        logging.error(f"error occured while extracting the text from pdf {str(e)}")
        raise e
