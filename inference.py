"""
SUCCESS shape:
{
    "success": True,
    "identification": {
        "confidence": 0.0-1.0,
        "names": {"nepali": str, "english": str, "latin": str}
    },
    "safety": {
        "classification": "safe" | "caution" | "toxic" | "poison",
        "notes": str            # optional
    },
    "medicinal_uses": [str, ...],           # optional
    "distribution": {"zones": [str], "elevation": str},   # optional
    "conservation": {"status": str, "legal_notes": str},  # optional
    "similar_species": [{"name": str, "warning": str}, ...]  # optional
}

FAILURE shape:
{
    "success": False,
    "reason": "low_confidence" | "no_match" | "not_a_plant",
    "message": str
}
--------------------------------------------------------------------------

WHERE THE REAL WORK GOES (replace the STUB section below):
    1. tensor = preprocess(image_bytes)
    2. species, confidence = classifier.predict(tensor)   # Leader 2's .pt model
    3. info = rag_lookup(species)                          # Leader 1's ChromaDB + Groq
    4. return build_success(species, confidence, info)  OR a failure dict
"""


_SAMPLES = [
    {
        "success": True,
        "identification": {"confidence": 0.91,
            "names": {"nepali": "टिमुर", "english": "Nepal Pepper", "latin": "Zanthoxylum armatum"}},
        "safety": {"classification": "safe",
            "notes": "Widely used as spice and remedy. Culinary amounts are safe for most people."},
        "medicinal_uses": [
            "Chewed or gargled for toothache and gum pain",
            "Digestive aid for bloating and indigestion",
            "Dried fruit used in cold and cough remedies",
        ],
        "distribution": {"zones": ["Hills", "Terai"], "elevation": "1,100–2,500 m"},
        "conservation": {"status": "Least Concern", "legal_notes": "No harvesting restriction"},
        "similar_species": [],
    },
    {
        "success": True,
        "identification": {"confidence": 0.86,
            "names": {"nepali": "बिख / अतिविष", "english": "Monkshood", "latin": "Aconitum spp."}},
        "safety": {"classification": "poison",
            "notes": "Contains aconitine. Highly toxic — ingestion can be fatal. Even sap contact can cause numbness."},
        "medicinal_uses": ["Used only in heavily processed, detoxified form in classical Ayurveda — never raw"],
        "distribution": {"zones": ["Himalaya"], "elevation": "2,500–4,500 m"},
        "conservation": {"status": "Protected in several districts", "legal_notes": "Collection restricted; permit required"},
        "similar_species": [
            {"name": "Delphinium (larkspur)", "warning": "also toxic and easily confused when not flowering"}
        ],
    },
    {
        "success": True,
        "identification": {"confidence": 0.58,
            "names": {"nepali": "अनिश्चित", "english": "Possible Wild Mint", "latin": "Mentha sp.?"}},
        "safety": {"classification": "caution"},
        "medicinal_uses": [],
        "distribution": {"zones": ["Hills"]},
        "similar_species": [],
    },
    {
        "success": False,
        "reason": "no_match",
        "message": "This looks like a plant, but it doesn't match anything in the current Nepal dataset.",
    },
]
_state = {"i": 0}


def identify_plant(image_bytes: bytes) -> dict:
    """STUB: ignores the image and cycles through sample responses.
    Replace this whole function body with real inference — keep the signature."""
    result = _SAMPLES[_state["i"] % len(_SAMPLES)]
    _state["i"] += 1
    return result
