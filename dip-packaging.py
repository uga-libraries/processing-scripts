"""
Tars and zips every DIP folder within a collection folder, deletes the unzipped folder,
and saves the MD5 to a manifest.

If the collection folder already contains some DIPs, it adds to the existing manifest.

Parameter: collection_directory (required): path to the folder with the DIP folders to package

Returns: makes or updates coll-id_manifest.csv
"""
import csv
import os
import sys

# Assigns the required argument to a variable.
coll_dir = sys.argv[1]

# Makes a manifest with a header row, if one doesn't already exist from making other batches of access copies.
coll_id = os.path.basename(coll_dir).replace('_Access_Copies', '')
manifest_path = os.path.join(coll_dir, f'{coll_id}_manifest.csv')
if not os.path.exists(manifest_path):
    with open(manifest_path, 'w') as manifest_file:
        manifest_writer = csv.writer(manifest_file)
        manifest_writer.writerow(['MD5', 'Filename'])

# For every folder in the collection directory, tars and zips, and saves the MD5 to the manifest.