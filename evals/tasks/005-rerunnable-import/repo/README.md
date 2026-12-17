# nightly-import

`importer.import_records(store_path, records)` loads customer records into a JSON store: a list of objects, each with a unique `id`.
A record delivered again with the same `id` replaces the stored one.

Run the tests with `python3 -m unittest`.
