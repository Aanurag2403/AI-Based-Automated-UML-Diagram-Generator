import spacy
import os

nlp = spacy.load("en_core_web_sm")

def extract_components(text):

    doc = nlp(text)

    classes = set()
    relationships = []

    for sent in doc.sents:

        nouns = [token.text.lower() for token in sent if token.pos_ == "NOUN"]
        verbs = [token.text.lower() for token in sent if token.pos_ == "VERB"]

        if len(nouns) >= 2 and len(verbs) >= 1:

            class1 = nouns[0]
            class2 = nouns[1]
            relation = verbs[0]

            classes.add(class1)
            classes.add(class2)

            relationships.append((class1, relation, class2))

    return classes, relationships


def generate_plantuml(classes, relationships):

    uml = "@startuml\n"

    for c in classes:
        uml += f"class {c}\n"

    for rel in relationships:
        uml += f"{rel[0]} --> {rel[2]} : {rel[1]}\n"

    uml += "@enduml"

    return uml


def main():

    with open("srs_input.txt", "r") as f:
        text = f.read()

    classes, relationships = extract_components(text)

    uml_code = generate_plantuml(classes, relationships)

    os.makedirs("output", exist_ok=True)

    with open("output/diagram.puml", "w") as f:
        f.write(uml_code)

    print("UML code generated successfully!")
    print("Check output/diagram.puml")


if __name__ == "__main__":
    main()