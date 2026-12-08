import os
import pandas as pd
import shutil
import subprocess
import unittest


def coll_dir_list():
    """Make a list of the contents of the collection directory"""
    item_list = []
    for item in os.listdir('test-123_Access_Copies'):
        item_list.append(item)
    return item_list


def manifest_list():
    """Make a list of the contents of the manifest"""
    df = pd.read_csv(os.path.join('test-123_Access_Copies', 'test-123_manifest.csv'), dtype=str)
    df_list = [df.columns.tolist()] + df.values.tolist()
    return df_list



class MyTestCase(unittest.TestCase):

    def tearDown(self):
        """Deletes the test output, if made"""
        if os.path.exists('test-123_Access_Copies'):
            shutil.rmtree('test-123_Access_Copies')

    def test_manifest(self):
        """Test for when there is pre-existing manifest"""
        # Makes a copy of the test input, since the script alters it, and runs the script.
        shutil.copytree('manifest', 'test-123_Access_Copies')
        script_path = os.path.join('..', '..', 'dip-packaging.py')
        subprocess.run(f'python {script_path} test-123_Access_Copies', shell=True)

        # Tests the contents of the collection directory.
        result = coll_dir_list()
        expected = ['test-123-access-000001_Title A.tar.bz2',
                    'test-123-access-000002_Title B.tar.bz2',
                    'test-123-access-000003_Title C.tar.bz2',
                    'test-123_manifest.csv']
        self.assertEqual(expected, result, "Problem with test for manifest, directory")

        # Tests the contents of the manifest.
        result = manifest_list()
        expected = [['MD5', 'Filename'],
                    ['e09dc03b60bc40dac74e112e2b86f1e1', 'test-123-access-000001_Title A.tar.bz2'],
                    ['c70642f207ec116ca9998a298f7a87ab', 'test-123-access-000002_Title B.tar.bz2'],
                    ['34cf511cb660822ac78ccc389edab297', 'test-123-access-000003_Title C.tar.bz2']]
        self.assertEqual(expected, result, "Problem with test for manifest, manifest_csv")

    def test_no_manifest(self):
        """Test for when there is not a pre-existing manifest"""
        # Makes a copy of the test input, since the script alters it, and runs the script.
        shutil.copytree('no_manifest', 'test-123_Access_Copies')
        script_path = os.path.join('..', '..', 'dip-packaging.py')
        subprocess.run(f'python {script_path} test-123_Access_Copies', shell=True)

        # Tests the contents of the collection directory.
        result = coll_dir_list()
        expected = ['test-123-access-000001_Title A.tar.bz2',
                    'test-123-access-000002_Title B.tar.bz2',
                    'test-123-access-000003_Title C.tar.bz2',
                    'test-123_manifest.csv']
        self.assertEqual(expected, result, "Problem with test for no_manifest, directory")

        # Tests the contents of the manifest.
        result = manifest_list()
        expected = [['MD5', 'Filename'],
                    ['e09dc03b60bc40dac74e112e2b86f1e1', 'test-123-access-000001_Title A.tar.bz2'],
                    ['53798aebabe28fed409d74fce865a7a3', 'test-123-access-000002_Title B.tar.bz2'],
                    ['4edd56be468c502b0ceff433a907d2a0', 'test-123-access-000003_Title C.tar.bz2']]
        self.assertEqual(expected, result, "Problem with test for no_manifest, manifest_csv")

    def test_error_argument_number(self):
        """Test for when the script exits because the number of arguments is incorrect"""
        script_path = os.path.join('..', '..', 'dip-packaging.py')

        # Tests the script exits.
        with self.assertRaises(subprocess.CalledProcessError):
            subprocess.run(f'python {script_path}', shell=True, check=True, stdout=subprocess.PIPE)

        # Tests the script prints the expected error.
        printed = subprocess.run(f'python {script_path}', shell=True, stdout=subprocess.PIPE)
        result = printed.stdout.decode("utf-8")
        expected = "Do not have the single required argument, collection directory\r\n"
        self.assertEqual(expected, result, "Problem with test for error_argument_number")

    def test_error_argument_value(self):
        """Test for when the script exits because the provided collection directory is incorrect"""
        script_path = os.path.join('..', '..', 'dip-packaging.py')

        # Tests the script exits.
        with self.assertRaises(subprocess.CalledProcessError):
            subprocess.run(f'python {script_path} dir_missing', shell=True, check=True, stdout=subprocess.PIPE)

        # Tests the script prints the expected error.
        printed = subprocess.run(f'python {script_path} dir_missing', shell=True, stdout=subprocess.PIPE)
        result = printed.stdout.decode("utf-8")
        expected = "Required argument, collection directory, is not a valid directory\r\n"
        self.assertEqual(expected, result, "Problem with test for error_argument_value")

    def test_error_collection_folder(self):
        """Test for when the script doesn't run because the collection folder is incorrect"""
        script_path = os.path.join('..', '..', 'dip-packaging.py')

        # Tests the script exits.
        with self.assertRaises(subprocess.CalledProcessError):
            subprocess.run(f'python {script_path} coll_id_error', shell=True, check=True, stdout=subprocess.PIPE)

        # Tests the script prints the expected error.
        printed = subprocess.run(f'python {script_path} coll_id_error', shell=True, stdout=subprocess.PIPE)
        result = printed.stdout.decode("utf-8")
        expected = "Collection folder does not follow required naming convention CollID_Access_Copies\r\n"
        self.assertEqual(expected, result, "Problem with test for error_collection_folder")


if __name__ == '__main__':
    unittest.main()
