"""
Tars and zips every DIP folder within a collection folder, deletes the unzipped folder,
and saves the MD5 of each zip to a manifest.

If the collection folder already contains some DIPs, it adds to the existing manifest.

Parameter: collection_directory (required): path to the folder with the DIP folders to package
           It must be named collectionid_Access_Copies

Returns: makes or updates coll-id_manifest.csv
"""
import csv
import hashlib
import os
import shutil
import sys
import tarfile


def check_argument(arguments):
    """Checks the one required argument is provided and a valid directory, and return if so"""
    if len(arguments) == 2:
        directory = arguments[1]
        if os.path.exists(directory):
            if directory.endswith('_Access_Copies'):
                return arguments[1]
            else:
                print("Collection folder does not follow required naming convention CollID_Access_Copies")
                sys.exit(1)
        else:
            print("Required argument, collection directory, is not a valid directory")
            sys.exit(1)
    else:
        print("Do not have the single required argument, collection directory")
        sys.exit(1)

def update_manifest(manifest, row):
    """Adds a row to the manifest"""
    with open(manifest, 'a', newline='') as manifest_file:
        manifest_writer = csv.writer(manifest_file)
        manifest_writer.writerow(row)


if __name__ == '__main__':

    # Verifies the required argument is present and a valid directory. If not, exits the script.
    coll_dir = check_argument(sys.argv)

    # Makes a manifest with a header row, if one doesn't already exist from making other batches of access copies.
    coll_id = os.path.basename(coll_dir).replace('_Access_Copies', '')
    manifest_path = os.path.join(coll_dir, f'{coll_id}_manifest.csv')
    if not os.path.exists(manifest_path):
        update_manifest(manifest_path, ['MD5', 'Filename'])

    for item in os.listdir(coll_dir):
        # Finds every DIP (folder) in the collection directory.
        # Skips any files, which include the manifest and any zips from previously finished DIPs.
        if os.path.isdir(os.path.join(coll_dir, item)):
            dip_path = os.path.join(coll_dir, item)

            # Tar and bz2 the contents of the folder to a single zip.
            # Not sure what errors we might encounter,
            # so adding general error handling to avoid deleting if there are errors.
            try:
                zip_path = dip_path + ".tar.bz2"
                with tarfile.open(zip_path, "w:bz2") as tar:
                    tar.add(dip_path, arcname=item)
            except:
                print(f"Unable to zip {item} - exiting the script")
                sys.exit(1)

            # Delete the unzipped DIP folder.
            shutil.rmtree(dip_path)

            # Calculate the MD5 and saves it to the manifest.
            with open(zip_path, 'rb') as zip_file:
                md5 = hashlib.md5(zip_file.read()).hexdigest()
            update_manifest(manifest_path, [md5, os.path.basename(zip_path)])
