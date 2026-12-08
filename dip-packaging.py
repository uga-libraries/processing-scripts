"""
Tars and zips every DIP folder within a collection folder, deletes the unzipped folder,
and saves the MD5 to a manifest.

If the collection folder already contains some DIPs, it adds to the existing manifest.

Parameter:
    collection_directory (required): path to the folder with the DIP folders to package
    collection_id (required): collection identifier, typically dept-###

Returns: makes or updates coll-id_manifest.csv
"""
import sys

# Assigns the required arguments to variables.
coll_dir = sys.argv[1]
coll_id = sys.argv[2]

# Makes a manifest with a header row, if one doesn't already exist from making other batches of access copies.

# For every folder in the collection directory, tars and zips, and saves the MD5 to the manifest.