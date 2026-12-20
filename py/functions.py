from pathlib import Path
import pandas as pd
import numpy as np
import urllib.request


def get_data(filepath):
    """
    Load the Kepler KOI dataset.

    Download it from NASA if it is not already stored locally.
    """
    filepath = Path(filepath)

    url = (
        "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?"
        "query=select+*+from+cumulative&format=csv"
    )

    if not filepath.exists():
        print("Dataset not found locally. Downloading...")
        filepath.parent.mkdir(parents=True, exist_ok=True)

        try:
            urllib.request.urlretrieve(url, filepath)
            print("Download complete.")
        except Exception as e:
            if filepath.exists():
                filepath.unlink()
            raise RuntimeError(f"Unable to download dataset: {e}")

    else:
        print("Loading existing local dataset.")

    return pd.read_csv(filepath)


def get_physical_features():
    """Return the selected physical features."""
    return [
        "koi_period", "koi_prad", "koi_depth", "koi_duration",
        "koi_impact", "koi_teq", "koi_steff", "koi_slogg",
        "koi_srad", "koi_smass"
    ]


def get_feature_groups(df, physical_features):
    """Identify the expanded feature set and its feature groups."""

    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()

    excluded = {
        "kepid", "ra", "dec", "koi_count",
        "koi_tce_plnt_num", "koi_time0", "koi_time0bk",
        "koi_score", "koi_fpflag_nt", "koi_fpflag_ss",
        "koi_fpflag_co", "koi_fpflag_ec",
        "koi_model_dof", "koi_model_chisq",
        "koi_disposition", "koi_pdisposition",
        "koi_fwm_sra", "koi_fwm_sra_err",
        "koi_fwm_sdec", "koi_fwm_sdec_err"
    }

    expanded_features = [
        col for col in numeric_cols
        if col not in excluded
        and not col.startswith(("ra_", "dec_", "koi_time0"))
        and df[col].nunique(dropna=True) > 1
    ]

    centroid_prefixes = (
        "koi_fwm_sra", "koi_fwm_sdec", "koi_fwm_srao",
        "koi_fwm_sdeco", "koi_fwm_prao", "koi_fwm_pdeco",
        "koi_dicco_", "koi_dikco_"
    )

    centroid_features = [
        col for col in expanded_features
        if col.startswith(centroid_prefixes)
        and col not in physical_features
    ]

    uncertainty_features = [
        col for col in expanded_features
        if "_err" in col
        and col not in physical_features
        and col not in centroid_features
    ]

    detection_candidates = [
        "koi_num_transits", "koi_max_sngle_ev",
        "koi_max_mult_ev", "koi_bin_oedp_sig",
        "koi_model_snr", "koi_fwm_stat_sig",
        "koi_ldm_coeff1", "koi_ldm_coeff2"
    ]

    detection_features = [
        col for col in detection_candidates
        if col in expanded_features
        and col not in physical_features
    ]

    grouped_features = (
        physical_features + uncertainty_features
        + detection_features + centroid_features
    )

    other_features = [
        col for col in expanded_features
        if col not in grouped_features
    ]

    return {
        "physical": physical_features,
        "uncertainty": uncertainty_features,
        "detection": detection_features,
        "centroid": centroid_features,
        "other": other_features,
        "expanded": expanded_features
    }
