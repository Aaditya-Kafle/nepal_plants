You need Python 3.10+ installed. From inside the project folder:

bashpython -m pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000

Then open http://localhost:8000 in your browser. Upload a photo, press
Identify plant, and you'll get a result card.

inference.py exposes one function:

pythonidentify_plant(image_bytes: bytes) -> dict

Whoever builds the model replaces the body of this function. As long as it
returns one of these two shapes, the frontend and deployment need zero
changes.

Success:

json{
  "success": true,
  "identification": {
    "confidence": 0.91,
    "names": { "nepali": "टिमुर", "english": "Nepal Pepper", "latin": "Zanthoxylum armatum" }
  },
  "safety": { "classification": "safe", "notes": "..." },
  "medicinal_uses": ["..."],
  "distribution": { "zones": ["Hills", "Terai"], "elevation": "1,100–2,500 m" },
  "conservation": { "status": "Least Concern", "legal_notes": "..." },
  "similar_species": [ { "name": "Aconitum spp.", "warning": "highly toxic lookalike" } ]
}

classification must be one of: safe, caution, toxic, poison.
Everything except success, identification, and safety is optional.

Failure:

json{ "success": false, "reason": "low_confidence", "message": "..." }

reason must be one of: low_confidence, no_match, not_a_plant.

If confidence comes back below 0.65, the frontend hides the safety label and
shows an "uncertain — treat as a guess" state instead. This is deliberate: an
unsure model must never display a confident "Safe" verdict.


Merging the model (ML / RAG teammate)

You only touch two files:


inference.py — replace the body of identify_plant() with:


python  
    # 1. tensor = preprocess(image_bytes)
    # 2. species, confidence = classifier.predict(tensor)   # the .pt model
    # 3. info = rag_lookup(species)                          # ChromaDB + Groq
    # 4. return a dict matching the contract above