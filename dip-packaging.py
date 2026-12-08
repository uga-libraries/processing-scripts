"""
Tars and zips every DIP folder within a collection folder, deletes the unzipped folder,
and saves the MD5 to a manifest.

If the collection folder already contains some DIPs, it adds to the existing manifest.

Parameter: collection_directory (required): path to the folder with the DIP folders to package

Returns: makes or updates coll-id_manifest.csv
"""
import csv
import hashlib
import os
import shutil
import sys
import tarfile

# Assigns the required argument to a variable.
coll_dir = sys.argv[1]

# Makes a manifest with a header row, if one doesn't already exist from making other batches of access copies.
coll_id = os.path.basename(coll_dir).replace('_Access_Copies', '')
manifest_path = os.path.join(coll_dir, f'{coll_id}_manifest.csv')
if not os.path.exists(manifest_path):
    with open(manifest_path, 'w') as manifest_file:
        manifest_writer = csv.writer(manifest_file)
        manifest_writer.writerow(['MD5', 'Filename'])

for item in os.listdir(coll_dir):
    # Finds every DIP (folder) in the collection directory.
    # Skips any files, which include the manifest and any zips from previously finished DIPs.
    if os.path.isdir(os.path.join(coll_dir, item)):
        dip_path = os.path.join(coll_dir, item)

        # Tar and bz2 the contents of the folder to a single zip.
        zip_path = dip_path + ".tar.bz2"
        with tarfile.open(zip_path, "w:bz2") as tar:
            tar.add(dip_path, arcname=item)

        # Delete the unzipped DIP folder.
        shutil.rmtree(dip_path)

        # Calculate the MD5.
        with open(zip_path, 'rb') as zip_file:
            md5 = hashlib.md5(zip_file.read()).hexdigest()

        # Save MD5 and zip file name to the manifest.
        with open(manifest_path, 'a', newline='') as manifest_file:
            manifest_writer = csv.writer(manifest_file)
            manifest_writer.writerow([md5, os.path.basename(zip_path)])
