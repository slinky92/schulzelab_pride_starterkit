#!/usr/bin/env python3
# encoding: utf-8
import ursgal
import sys
import glob
import os

offsets = {
    "PA14_WT_Rep1": {
        "20220709_jcl_SSchulze_Pohlschroder_M1R1_Try_mem_370ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.49,
        "20220709_jcl_SSchulze_Pohlschroder_C1R1_Try_cyt_130ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 1.21,
        "20220709_jcl_SSchulze_Pohlschroder_S1R1_Try_sup_270ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.27,
    },
    "PA14_50300_Rep1": {
        "20220709_jcl_SSchulze_Pohlschroder_C4R1_Try_cyt_130ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.45,
        "20220709_jcl_SSchulze_Pohlschroder_M4R1_Try_mem_370ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.48,
        "20220709_jcl_SSchulze_Pohlschroder_S4R1_Try_sup_270ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.76,
    },
    "PA14_23460_Rep1": {
        "20220709_jcl_SSchulze_Pohlschroder_C6R1_Try_cyt_130ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.63,
        "20220709_jcl_SSchulze_Pohlschroder_M6R1_Try_mem_370ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.32,
        "20220709_jcl_SSchulze_Pohlschroder_S6R1_Try_sup_270ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.06,
    },
    "PA14_WT_Rep2": {
        "20220301_jlb_SSchulze_UPenn_M1R2Try_membrane_290ng_custom60min_Wat25cmBEH_1.idx.gz": -2.37,
        "20220302_jlb_SSchulze_UPenn_S1R2Try_sup_400ng_custom60min_Wat25cmBEH_1.idx.gz": -2.46,
        "20220305_jlb_SSchulze_UPenn_C1R2Try_cyto_400ng_custom60min_Wat25cmBEH_1.idx.gz": -2.38,
    },
    "PA14_50300_Rep2": {
        "20220302_jlb_SSchulze_UPenn_M4R2Try_memb_290ng_custom60min_Wat25cmBEH_1.idx.gz": -2.2,
        "20220302_jlb_SSchulze_UPenn_S4R2Try_sup_400ng_custom60min_Wat25cmBEH_1.idx.gz": -2.0,
        "20220305_jlb_SSchulze_UPenn_C4R2Try_cyto_400ng_custom60min_Wat25cmBEH_1.idx.gz": -2.29,
    },
    "PA14_23460_Rep2": {
        "20220302_jlb_SSchulze_UPenn_M6R2Try_memb_290ng_custom60min_Wat25cmBEH_1.idx.gz": -2.01,
        "20220302_jlb_SSchulze_UPenn_S6R2Try_sup_400ng_custom60min_Wat25cmBEH_1.idx.gz": -2.96,
        "20220305_jlb_SSchulze_UPenn_C6R2Try_cyto_400ng_custom60min_Wat25cmBEH_1.idx.gz": -1.93,
    },
    "PA14_WT_Rep3": {
        "20220709_jcl_SSchulze_Pohlschroder_C1R3_Try_cyt_130ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.61,
        "20220709_jcl_SSchulze_Pohlschroder_M1R3_Try_mem_370ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.83,
        "20220709_jcl_SSchulze_Pohlschroder_S1R3_Try_sup_270ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.23,
    },
    "PA14_50300_Rep3": {
        "20220709_jcl_SSchulze_Pohlschroder_C4R3_Try_cyt_130ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.5,
        "20220709_jcl_SSchulze_Pohlschroder_M4R3_Try_mem_370ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.34,
        "20220709_jcl_SSchulze_Pohlschroder_S4R3_Try_sup_270ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.63,
    },
    "PA14_23460_Rep3": {
        "20220709_jcl_SSchulze_Pohlschroder_C6R3_Try_cyt_130ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 1.04,
        "20220709_jcl_SSchulze_Pohlschroder_M6R3_Try_mem_370ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.53,
        "20220709_jcl_SSchulze_Pohlschroder_S6R3_Try_sup_270ng_60min_OTOThcd_Wat25cmBEH_1.idx.gz": 0.31,
    },
}


def main(
    folder=None,
    target_decoy_database=None,
):
    """
    Workflow for the analysis a dataset with one run per sample.
    Usage:
        python <script_name.py> <folder_with_mzML> <path_to_database>
    """
    # define folder with mzML_files as sys.argv[1]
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
        "xtandem_alanine",
        "msfragger_3_0",
        "msgfplus_v2019_07_03",
    ]

    validation_engine = "percolator_3_4_0"

    # define general parameters
    params = {
        "enzyme": "trypsin",
        "max_missed_cleavages": 2,
        "database": target_decoy_database,
        "-xmx": "64g",
        "cpus": 1,
        "precursor_mass_tolerance_unit": "ppm",
        "precursor_mass_tolerance_plus": 6,
        "precursor_mass_tolerance_minus": 6,
        "precursor_true_tolerance": 6,
        "frag_mass_tolerance": 300,
        "frag_mass_tolerance_unit": "ppm",
        "modifications": [
            "C,fix,any,Carbamidomethyl",
            "M,opt,any,Oxidation",
            "*,opt,Prot-N-term,Acetyl",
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
        "rounded_mass_decimals": 2,
    }

    # glycans are defined as variable modifications
    glyco_mods = [
        "",
        # # "Hex(1)",
        # # "Hex(2)",
        # # "Hex(3)",
        # "Pentose",  # Pent(1)
        # "Pent(2),+C10H16O8",
        # "Pent(3),+C15H24O12",
        # "Pent(4),+C20H32O16",
        # "Pent(5),+C25H40O20",
        # "Pent(6),+C30H48O24",
        # "Pent(7),+C35H56O28",
        # "Pent(8),+C40H64O32",
        # "dHex",  # dHex(1)
        # "dHex(2),+C12H20O8",
        # "dHex(3),+C18H30O12",
        # # variable
        # "dHexN(1)dHex(4),+C30H51O19N1",
        # "dHexN(1)dHex(4)Pent(1),+C35H59O23N1",
        # "dHexN(1)dHex(4)Hex(1),+C36H61O24N1",
        # # Cluster1
        # "dHexN(1)dHex(4)174(1),+C36H61O23N3",
        # "dHexN(1)dHex(3)Hex(1)174(1),+C36H61O24N3",
        # "Hex(2)HexNAc(3)",  # 'dHexN(1)dHex(3)HexA(1)174(1),+C36H59O25N3',
        # "dHexN(1)dHex(2)Hex(1)HexA(1)174(1),+C36H59O26N3",
        # "Hex(1)HexNAc(1)NeuAc(1)NeuGc(1)",  #'dHexN(1)dHex(2)HexA(2)174(1),+C36H57O27N3',
        # # Cluster2
        # "dHexN(1)dHex(4)Pent(1)174(1),+C41H69O27N3",
        # "dHexN(1)dHex(4)Hex(1)174(1),+C42H71O28N3",
        # "dHexN(1)dHex(3)Pent(1)Hex(1)174(1),+C41H69O28N3",
        # "dHexN(1)dHex(3)Hex(2)174(1),+C42H71O29N3",
        # "Hex(3)HexNAc(3)",  #'dHexN(1)dHex(3)Hex(1)HexA(1)174(1),+C42H69O30N3',
        # "dHexN(1)dHex(2)Hex(2)HexA(1)174(1),+C42H69O31N3",
        # # Cluster3
        # "dHexN(1)dHex(3)Pent(2)Hex(1)174(1),+C46H77N3O32",
        # "dHexN(1)dHex(4)Pent(1)Hex(1)174(1),+C47H79N3O32",
        # "dHexN(1)dHex(4)Hex(2)174(1),+C48H81N3O33",
        # "dHexN(1)dHex(3)Pent(1)Hex(2)174(1),+C47H79N3O33",
        # "dHexN(1)dHex(3)Hex(3)174(1),+C48H81N3O34",
        # "dHexN(1)dHex(2)Hex(3)HexA(1)174(1),+C48H79N3O36",
        # "dHexN(1)dHex(2)Hex(4)174(1),+C48H81N3O35",
        # # Cluster4
        # "dHexN(1)dHex(3)Pent(2)Hex(2)174(1),+C52H87N3O37",
        # "dHexN(1)dHex(4)Pent(1)Hex(2)174(1),+C53H89N3O37",
        # "dHexN(1)dHex(3)Pent(1)Hex(3)174(1),+C53H89N3O38",
        # "dHexN(1)dHex(2)Pent(1)Hex(4)174(1),+C53H89N3O39",
        # "dHexN(1)dHex(3)Hex(4)174(1),+C54H91N3O39",
        # "dHexN(1)dHex(2)Hex(5)174(1),+C54H91N3O40",
        # "dHexN(1)dHex(2)Hex(4)HexA(1)174(1),+C54H89N3O41",
        # # Cluster5
        # "dHexN(1)dHex(3)Pent(2)Hex(3)174(1),+C58H97N3O42",
        # "dHexN(1)dHex(3)Pent(1)Hex(4)174(1),+C59H99N3O43",
        # "dHexN(1)dHex(2)Pent(1)Hex(5)174(1),+C59H99N3O44",
        # "dHexN(1)dHex(3)Hex(5)174(1),+C60H101N3O44",
        # "dHexN(1)dHex(2)Hex(6)174(1),+C60H101N3O45",
        # "dHexN(1)dHex(2)Hex(5)HexA(1)174(1),+C60H99N3O46",
        # Phospho
        # "dHexPO4192,C12H22N1O10P1",
        # "dHex(1)PO3(1)130(1),+C12H22N1O9P1",
        # "dHex(1)PO3(1)130(1)Acetyl(1),+C14H24N1O10P1",
        # # pilin
        # "dHex(1)Pent(1)OHC4FmPse(1),+C27H44N3O16",
    ]

    uc = ursgal.UController(profile=mass_spectrometer, params=params)

    combined_pep_result_files = []
    for n, sample in enumerate(sorted(offsets.keys(), reverse=True)):
        # if "PA14_50300_" not in sample:
        #     continue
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
                        uc.params["modifications"].append("S,opt,any,{0}".format(mod))
                        uc.params["modifications"].append("T,opt,any,{0}".format(mod))
                        uc.params["prefix"] = mod.split(",")[0]

                    search_result = uc.search_mgf(
                        input_file=mgf_file,
                        engine=search_engine,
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
                        uc.params["modifications"].remove("S,opt,any,{0}".format(mod))
                        uc.params["modifications"].remove("T,opt,any,{0}".format(mod))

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
                engine_results_validated.append(validated_csv)

            merged_1engine_all_mods_validated = uc.execute_misc_engine(
                input_file=engine_results_validated,
                engine="merge_csvs",
                merge_duplicates=False,
            )
            validated_result_files.append(merged_1engine_all_mods_validated)

        uc.params["prefix"] = sample
        combined_pep_validated = uc.combine_search_results(
            input_files=validated_result_files,
            engine="combine_pep_1_0_0",
        )
        uc.params["prefix"] = ""
        uc.params["csv_filter_rules"] = [
            # ["Is decoy", "equals", "false"],
            ["combined PEP", "lte", 0.01],
            ["Conflicting uparam", "contains_not", "enzyme"],
        ]
        filtered_validated_results = uc.execute_misc_engine(
            input_file=combined_pep_validated,
            engine="filter_csv",
        )
        combined_pep_result_files.append(filtered_validated_results)

    uc.params["prefix"] = ""
    results_all_combined_pep = uc.execute_misc_engine(
        input_file=combined_pep_result_files,
        engine="merge_csvs",
        merge_duplicates=True,
    )

    uc.params.update(
        {
            "validation_score_field": "combined PEP",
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

    # uc.params["prefix"] = "Glyco_results"
    # uc.params["csv_filter_rules"] = [
    #     ["Modifications", "contains", "Hex"],
    #     # ['Sequence','contains_glycosite', 'N[^P][ST]']
    # ]
    # Glyco_filtered = uc.execute_misc_engine(
    #     input_file=sanitized_combined_results,
    #     engine="filter_csv",
    # )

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
