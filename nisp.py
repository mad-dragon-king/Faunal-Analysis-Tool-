import pandas as pd
def calculate_nisp(df, species_col='taxon_clean', bone_col='element_clean'):
    """
    计算 NISP（Number of Identified Specimens）。
    
    计入条件：
        - taxon_clean 不能为空
        - element_clean != 'unidentified'
    
    返回:
        nisp_df: DataFrame (species, nisp)
        excluded_df: 无法参与 NISP 的记录
    """

    # --- 1. 定义“有效记录”的逻辑 ------------------------------
    valid_species = df[species_col].notna() & (df[species_col].astype(str).str.strip() != "")
    valid_bone = df[bone_col].astype(str).str.lower().str.strip() != "unidentified"

    mask_included = valid_species & valid_bone

    # --- 2. 分离 included 与 excluded ----------------------------
    included_df = df[mask_included].copy()
    excluded_df = df[~mask_included].copy()

    # --- 3. 如果没有有效数据，返回空结构 ---------------------------
    if included_df.empty:
        return pd.DataFrame(columns=["species", "nisp"]), excluded_df

    # --- 4. 计算 NISP ---------------------------------------------
    nisp_series = included_df.groupby(species_col).size()

    nisp_df = nisp_series.reset_index()
    nisp_df.columns = ["species", "nisp"]

    return nisp_df, excluded_df
