#!/usr/bin/env python3
"""Measure the effect of requiring org.jooq in selected application files."""

import argparse
import csv
import hashlib
import sys
from collections import Counter
from pathlib import Path

from corpus_normalization import format_rate
from corpus_sample_sensitivity import read_rows


def verified_file_sets(repositories):
    schema = set()
    application = set()
    marked = set()
    hashes = {}
    for row in read_rows("corpus_source_manifest.csv"):
        key = (row["repository"], row["relative_path"])
        project = repositories / key[0].replace("/", "_")
        raw = (project / key[1]).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if digest != row["sha256"] or key in hashes:
            raise ValueError(f"Source manifest mismatch for {key}")
        hashes[key] = digest
        if row["source_role"] == "generated schema":
            schema.add(key)
        elif row["source_role"] == "application/query source":
            application.add(key)
            # The ASCII marker is invariant under the detector's two decoders.
            if b"org.jooq" in raw:
                marked.add(key)
        else:
            raise ValueError(f"Unknown source role for {key}")
    if (len(schema), len(application)) != (7226, 10762):
        raise ValueError("Unexpected corpus source-role counts")
    return schema, application, marked, hashes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repositories", type=Path, help="Historical Java source snapshot")
    schema, application, marked, hashes = verified_file_sets(parser.parse_args().repositories)

    flags_by_file = Counter()
    for row in read_rows("corpus_flag_alignment.csv"):
        key = (row["repository"], row["relative_path"])
        if hashes.get(key) != row["source_sha256"]:
            raise ValueError(f"Flag source hash does not match the manifest for {key}")
        flags_by_file[key] += 1
    if sum(flags_by_file.values()) != 15931 or len(flags_by_file) != 7653:
        raise ValueError("Unexpected corpus flag counts")

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("frame", "role", "eligible_files", "flagged_files", "flags",
                     "breadth_percent", "flags_per_100_eligible_files"))
    for frame, query_files in (("primary", application), ("org.jooq", marked)):
        for role, files in (("application/query source", query_files),
                            ("all selected files", schema | query_files)):
            count = len(files)
            flagged = len(flags_by_file.keys() & files)
            flags = sum(flags_by_file[key] for key in files)
            writer.writerow((frame, role, count, flagged, flags,
                             format_rate(flagged, count, 100),
                             format_rate(flags, count, 100)))


if __name__ == "__main__":
    main()
