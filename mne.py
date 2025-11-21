import pandas as pd

def calculate_mne(df, species_col='taxon_clean',
                  bone_col='element_clean', side_col='side_clean'):
    """
    计算每个物种的 MNE（Minimum Number of Elements）。
    返回 DataFrame：列为 species, bone_side, mne
    """
    rows = []

    for species, df_s in df.groupby(species_col):

        # 按骨骼部位 + 侧别分组
        for (bone, side), df_bs in df_s.groupby([bone_col, side_col]):

            # side 为空或 NaN（如椎骨、无侧性部位）
            if pd.isna(side) or side == '':
                bone_side = f"{bone}"
            else:
                bone_side = f"{bone}-{side}"

            # MNE = 出现次数
            rows.append({
                "species": species,
                "bone_side": bone_side,
                "mne": len(df_bs)
            })

    mne_df = pd.DataFrame(rows)
    return mne_df
