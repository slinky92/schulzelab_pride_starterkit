#!/usr/bin/env python3
# encoding: utf-8
import ursgal
import sys
import glob
import os

# Insert offset dictionary from the MSFragger output here

offsets = {
    "WT1":{
        'P20210602373_F1.mzML': -0.59,
         'P20210602373_F10.mzML': -0.43,
         'P20210602373_F2.mzML': -0.51,
         'P20210602373_F3.mzML': 0,
         'P20210602373_F4.mzML': -0.0,
         'P20210602373_F5.mzML': 0.3,
         'P20210602373_F6.mzML': 0.07,
         'P20210602373_F7.mzML': -0.33,
         'P20210602373_F8.mzML': -0.21,
         'P20210602373_F9.mzML': -0.37}
}


def main(folder=None, target_decoy_database=None):
    """
    Workflow for the analysis a dataset with one run per sample.
    Usage:
        python <script_name.py> <folder_with_mzML> <path_to_database>
    """
    mzML_files = []
    for mzml in glob.glob(os.path.join(folder, "*.mzML")):
        mzML_files.append(os.path.basename(mzml))
    offset_files = []
    for sample in offsets.keys():
        for spec_file in offsets[sample].keys():
            offset_files.append(spec_file)
    for mzml in mzML_files:
        if mzml not in offset_files:
            print("mzML file in folder but NOT in offset dict: {}".format(mzml))
            exit()
    for sample in offset_files:
        if sample not in mzML_files:
            print("Sample in offset dict but mzML file NOT in folder: {}".format(sample))
            exit()

    mass_spectrometer = "QExactive+"
    search_engines = [
        # "xtandem_alanine",
        "msfragger_3_0",
        # "msgfplus_v2019_07_03",
    ]

    validation_engine = "percolator_3_4_0"

    # define general parameters
    params = {
        # "pymzml_spec_id_attribute": {"index": None},
        # "signal_to_noise_threshold": 1.0,
        "enzyme": "trypsin",
        "max_missed_cleavages": 2,
        "database": target_decoy_database,
        "-xmx": "64g",
        "cpus": 1,
        # "msfragger_track_zero_topN": 10,
        # "num_match_spec": 1,
        # "msfragger_zero_bin_accept_expect": 0.1,
        # "msfragger_zero_bin_mult_expect": 0.00001,
        "precursor_mass_tolerance_unit": "ppm", # MSFragger output values all in ppm
        "precursor_mass_tolerance_plus": 17, # Prec tolerance from MSFragger optimization
        "precursor_mass_tolerance_minus": 17, # Prec tolerance from MSFragger optimization
        "precursor_true_tolerance": 4, # Prec tolerance from MSFragger optimization
        "frag_mass_tolerance": 100, # Frag tolerance from MSFragger optimization
        "frag_mass_tolerance_unit": "ppm", # MSFragger output values all in ppm
        "modifications": [ # keep the same as the PRDIE optimization
            "C,fix,any,Carbamidomethyl",
            # "K,opt,any,Acetyl",
            # "N,opt,any,Deamidated",
            # "Q,opt,any,Deamidated",
            "M,opt,any,Oxidation",
            # "Q,opt,Prot-N-term,Pyro-glu",
            # "*,opt,Prot-N-term,Acetyl",
            # "*,fix,N-term,iTRAQ8plex",
            # "K,opt,any,iTRAQ8plex",
            # "Y,opt,any,iTRAQ8plex",
            "*,fix,N-term,TMTpro",
            "K,opt,any,TMTpro",
            "Y,opt,any,TMTpro",
        ],
        "use_pyqms_for_mz_calculation": True,
        "peptide_mapper_class_version": "UPeptideMapper_v4",
        "psm_defining_colnames": [
            "Spectrum Title",
            "Sequence",
            "Modifications",
            "Charge",
            "Is decoy",
            "Mass Difference",
        ],
        "calibrate_mass": "no_calibration",
        "use_spectrum_charge": True,
        "percolator_post_processing": "tdc",
        "modifications_offsets": {
            "chemical_formulas": [],
            "masses": [
                0,
            ],
            "glycans": list(
                set(
                    [
                        "Pent(1)",
                        "Pent(2)",
                        "Pent(3)",
                        "Pent(4)",
                        "Pent(5)",
                        "Pent(6)",
                        "Pent(7)",
                        "Pent(8)",
                        "dHex(1)",
                        "dHex(2)",
                        "dHex(3)",
                        # variable
                        "dHexN(1)dHex(4)",
                        "dHexN(1)dHex(4)Pent(1)",
                        "dHexN(1)dHex(4)Hex(1)",
                        # Cluster1
                        "dHexN(1)dHex(4)174(1)",
                        "dHexN(1)dHex(3)Hex(1)174(1)",
                        "dHexN(1)dHex(3)HexA(1)174(1)",
                        "dHexN(1)dHex(2)Hex(1)HexA(1)174(1)",
                        "dHexN(1)dHex(2)HexA(2)174(1)",
                        # Cluster2
                        "dHexN(1)dHex(4)Pent(1)174(1)",
                        "dHexN(1)dHex(4)Hex(1)174(1)",
                        "dHexN(1)dHex(3)Pent(1)Hex(1)174(1)",
                        "dHexN(1)dHex(3)Hex(2)174(1)",
                        "dHexN(1)dHex(3)Hex(1)HexA(1)174(1)",
                        "dHexN(1)dHex(2)Hex(2)HexA(1)174(1)",
                        # Cluster3
                        "dHexN(1)dHex(3)Pent(2)Hex(1)174(1)",
                        "dHexN(1)dHex(4)Pent(1)Hex(1)174(1)",
                        "dHexN(1)dHex(4)Hex(2)174(1)",
                        "dHexN(1)dHex(3)Pent(1)Hex(2)174(1)",
                        "dHexN(1)dHex(3)Hex(3)174(1)",
                        "dHexN(1)dHex(2)Hex(3)HexA(1)174(1)",
                        "dHexN(1)dHex(2)Hex(4)174(1)",
                        # Cluster4
                        "dHexN(1)dHex(3)Pent(2)Hex(2)174(1)",
                        "dHexN(1)dHex(4)Pent(1)Hex(2)174(1)",
                        "dHexN(1)dHex(3)Pent(1)Hex(3)174(1)",
                        "dHexN(1)dHex(2)Pent(1)Hex(4)174(1)",
                        "dHexN(1)dHex(3)Hex(4)174(1)",
                        "dHexN(1)dHex(2)Hex(5)174(1)",
                        "dHexN(1)dHex(2)Hex(4)HexA(1)174(1)",
                        # Cluster5
                        "dHexN(1)dHex(3)Pent(2)Hex(3)174(1)",
                        "dHexN(1)dHex(3)Pent(1)Hex(4)174(1)",
                        "dHexN(1)dHex(2)Pent(1)Hex(5)174(1)",
                        "dHexN(1)dHex(3)Hex(5)174(1)",
                        "dHexN(1)dHex(2)Hex(6)174(1)",
                        "dHexN(1)dHex(2)Hex(5)HexA(1)174(1)",
                        # Phospho
                        # "dHexPO4192,C12H22N1O10P1",
                        "dHex(1)PO3(1)129(1)",
                        # pilin
                        "dHex(1)Pent(1)OHC4FmPse(1)",
                    ]
                )
            ),
            "unimods": [],
        },
        "modifications_y_ion_offsets": {
            "chemical_formulas": [],
            "masses": [
                0,
            ],
            "glycans": [],
            "unimods": [],
        },
        "diagnostic_fragments": {
            "chemical_formulas": [],
            "masses": [0],
            "glycans": [],
            "unimods": [],
        },
        "msfragger_labile_mode": "labile",
        "deltamass_allowed_residues": "ST",
    }

    # glycans are defined as variable modifications
    glyco_mods = [
        "",
    ]

    uc = ursgal.UController(profile=mass_spectrometer, params=params)

    combined_merged_result_files = []
    for n, sample in enumerate(sorted(offsets.keys(), reverse=True)):
        validated_result_files = []
        for search_engine in search_engines:
            engine_results_validated = []
            for n, mod in enumerate(glyco_mods):
                results_one_mod = []
                for spec_file in sorted(offsets[sample].keys()):
                    basename = spec_file
                    dirname = os.path.join(folder)
                    offset = offsets[sample][basename]
                    spec_file_path = os.path.join(dirname, basename)
                    if offset == "skip":
                        continue
                    uc.params["machine_offset_in_ppm"] = offset
                    mgf_file = uc.convert(
                        input_file=spec_file_path,
                        engine="mzml2mgf_2_0_0",
                    )

                    if n != 0:
                        uc.params["modifications"].append(mod)
                        uc.params["prefix"] = mod.split(",")[3]

                    search_result = uc.search_mgf(
                        input_file=mgf_file,
                        engine=search_engine,
                        force=True,
                    )
                    uc.params["prefix"] = ""

                    converted_result = uc.convert(
                        input_file=search_result,
                        guess_engine=True,
                    )

                    mapped_results = uc.execute_misc_engine(
                        input_file=converted_result,
                        engine="upeptide_mapper",
                    )

                    unified_search_results = uc.execute_misc_engine(
                        input_file=mapped_results, engine="unify_csv"
                    )

                    results_one_mod.append(unified_search_results)
                    if n != 0:
                        uc.params["modifications"].remove(mod)

                uc.params["prefix"] = sample
                merged_1engine_1mod_1sample = uc.execute_misc_engine(
                    input_file=results_one_mod,
                    engine="merge_csvs",
                    # merge_duplicates=True,
                )
                uc.params["prefix"] = ""
                # engine_results_unvalidated.append(merged_1engine_1mod_1sample)

                validated_csv = uc.validate(
                    input_file=merged_1engine_1mod_1sample,
                    engine=validation_engine,
                )
                uc.params["csv_filter_rules"] = [
                    ["Is decoy", "equals", "false"],
                    ["PEP", "lte", 0.01],
                    ["Conflicting uparam", "contains_not", "enzyme"],
                ]
                filtered_validated_results = uc.execute_misc_engine(
                    input_file=validated_csv,
                    engine="filter_csv",
                )
                engine_results_validated.append(filtered_validated_results)

            merged_1engine_all_mods_validated = uc.execute_misc_engine(
                input_file=engine_results_validated,
                engine="merge_csvs",
                merge_duplicates=False,
            )
            validated_result_files.append(merged_1engine_all_mods_validated)

        uc.params["prefix"] = sample
        merged_sample = uc.execute_misc_engine(
            input_file=validated_result_files,
            engine="merge_csvs",
            merge_duplicates=False,
        )
        uc.params["prefix"] = ""
        combined_merged_result_files.append(merged_sample)

    uc.params["prefix"] = ""
    results_all_combined_pep = uc.execute_misc_engine(
        input_file=combined_merged_result_files,
        engine="merge_csvs",
        merge_duplicates=True,
    )

    uc.params.update(
        {
            "validation_score_field": "PEP",
            "bigger_scores_better": False,
            "num_compared_psms": 10,
            "accept_conflicting_psms": False,
            "threshold_is_log10": True,
            "score_diff_threshold": 1,
            "psm_defining_colnames": [
                "Spectrum Title",
                "Sequence",
            ],
        }
    )

    sanitized_combined_results = uc.execute_misc_engine(
        input_file=results_all_combined_pep,
        engine="sanitize_csv",
    )

    uc.params["prefix"] = "Glyco_results"
    uc.params["csv_filter_rules"] = [
        ["Glycan", "contains_element_of_list", ["Hex", "Pent"]],
        # ['Sequence','contains_glycosite', 'N[^P][ST]']
    ]
    Glyco_filtered = uc.execute_misc_engine(
        input_file=sanitized_combined_results,
        engine="filter_csv",
    )


# uc.params["prefix"] = "Glyco_glycosite"
# uc.params["csv_filter_rules"] = [
#     ["Modifications", "contains", "Hex"],
#     ["Sequence", "contains_glycosite", "N[^P][ST]"],
# ]
# Glyco_filtered = uc.execute_misc_engine(
#     input_file=sanitized_combined_results,
#     engine="filter_csv",
# )
# uc.params["prefix"] = ""


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(main.__doc__)
        exit()
    main(
        folder=sys.argv[1],
        target_decoy_database=sys.argv[2],
    )
