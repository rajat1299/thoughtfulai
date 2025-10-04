# Package Sorter

A Python implementation for sorting packages based on dimensions and mass.

## Usage

```python
from sorter import sort

# Example usage
result = sort(width=10, height=20, length=15, mass=5)
print(result)  # Output: "STANDARD"
```

## Running Tests

```bash
pytest tests/
```

## Sorting Logic

- **STANDARD**: Package is neither bulky nor heavy
- **SPECIAL**: Package is either bulky OR heavy (but not both)
- **REJECTED**: Package is both bulky AND heavy

### Criteria:
- **Bulky**: Volume ≥ 1,000,000 cm³ OR any dimension ≥ 150 cm
- **Heavy**: Mass ≥ 20 kg
