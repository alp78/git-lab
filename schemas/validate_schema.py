"""Validate JSON event samples against their JSON Schema definitions."""

import json
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    print("::error::jsonschema not installed — run: pip install jsonschema")
    sys.exit(1)


def validate_samples(schema_dir: Path, samples_dir: Path) -> int:
    """Validate all sample files against their corresponding schemas.

    Returns the number of validation errors found.
    """
    errors = 0
    schema_files = sorted(schema_dir.glob("*.json"))

    if not schema_files:
        print("::warning::No schema files found")
        return 0

    for schema_path in schema_files:
        schema = json.loads(schema_path.read_text())
        sample_path = samples_dir / f"sample_{schema_path.name}"

        if not sample_path.exists():
            print(f"::notice::No sample file for {schema_path.name}, skipping")
            continue

        samples = json.loads(sample_path.read_text())
        if not isinstance(samples, list):
            samples = [samples]

        validator = jsonschema.Draft7Validator(schema)

        for i, sample in enumerate(samples):
            errs = list(validator.iter_errors(sample))
            if errs:
                for err in errs:
                    print(
                        f"::error file={sample_path},title=Schema violation::"
                        f"Sample {i} in {sample_path.name}: {err.message}"
                    )
                errors += len(errs)
            else:
                print(f"  ✓ {sample_path.name}[{i}] valid against {schema_path.name}")

    return errors


if __name__ == "__main__":
    schema_dir = Path("schemas")
    samples_dir = Path("schemas/samples")

    if not samples_dir.exists():
        print("::warning::No samples directory found, creating with example")
        samples_dir.mkdir(exist_ok=True)

    total_errors = validate_samples(schema_dir, samples_dir)

    print(f"\n{'=' * 40}")
    print(f"Schema validation complete: {total_errors} error(s)")
    if total_errors > 0:
        sys.exit(1)
    print("All samples valid ✓")
