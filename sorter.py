def sort(width: float, height: float, length: float, mass: float) -> str:
    """Return the dispatch stack for a package based on dimensions (cm) and mass (kg)."""
    volume = width * height * length
    bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
    heavy = mass >= 20
    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"
