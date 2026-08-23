from deep_translator import GoogleTranslator

text = input("Please wite text:  ")
def translator(text: str):
    translated_en = GoogleTranslator(source="auto", target="en").translate(text)
    translated_de = GoogleTranslator(source="auto", target="de").translate(text)

    # print(f"de: {translated_de}\nen: {translated_en}")
    return {"en": translated_en, "de": translated_de}

a = translator(text)

print(f"en: {a["en"]}, de: {a["de"]}")
slug = a["en"].replace(" ", "-")
print(f"slug: {slug}")