#!/usr/bin/env python3
# encoding: utf-8

import ursgal
import os


def main():
    """
    Downloads an example file from PRIDE

    usage:
        ./get_file_from_ftp_server_example.py


    This is an simple example which shows how to load data from a ftp server.


    """
    # from ftplib import FTP
    # ftp = FTP("ftp.pride.ebi.ac.uk")
    # ftp.login()
    # ftp.cwd('pride/data/archive/2020/06/PXD014877/')
    # ftp.retrlines('LIST')
    params = {
        "ftp_url": "ftp://ftp.pride.ebi.ac.uk",
        # 'ftp_login': 'PASS00269',
        # 'ftp_password': 'FI4645a',
        "ftp_folder": "/pride/data/archive/20XX/XX/PXDXXXXXX", # edit the ftp_folder to your dataset's ftp path
        "ftp_include_ext": [
            "raw" # edit the extension to the extension of your data files
        ],
        "ftp_output_folder": "/shared/rc/proteome/Pseudomonas_aeruginosa_prideanalysis/PXDXXXXXX", # edit the ftp_output_folder to your dataset's folder
    }
    if os.path.exists(params["ftp_output_folder"]) is False:
        print("Ceated folder: {0}".format(params["ftp_output_folder"]))
        os.mkdir(params["ftp_output_folder"])
    R = ursgal.UController(params=params)
    R.fetch_file(engine="get_ftp_files_1_0_0")
    return


if __name__ == "__main__":
    main()
