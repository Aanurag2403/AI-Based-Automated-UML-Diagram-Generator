# AI-Based Automated UML Diagram Generator

This project converts Software Requirement Specification (SRS) text into UML Class Diagrams using NLP.

## Features
- Extracts classes and relationships from SRS text
- Generates PlantUML code
- Simple and extendable for AI/ML improvements

## Installation
pip install -r requirements.txt
python -m spacy download en_core_web_sm

## Run
python uml_generator.py

Generated UML will be saved in output/diagram.puml