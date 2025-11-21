import pandas as pd

def calculate_mni(df,
                  species_col='taxon_clean',
                  bone_col='element_clean',
                  side_col='side_clean'):
    """
    计算 MNI，并输出：
      1) mni_df：每个物种的 MNI 及贡献骨骼
      2) excluded_df：未被纳入 MNI 的数据（含原因）
    """

    # ========= 1) 过滤 —— 哪些能用于 MNI =========
    valid_mask = (
        df[species_col].notna() &
        (df[species_col] != "") &
        df[bone_col].notna() &
        (df[bone_col] != "") &
        (df[bone_col] != "unidentified")
    )

    df_valid = df[valid_mask].copy()
    excluded_df = df[~valid_mask].copy()
    excluded_df["exclude_reason"] = ""

    # 标注排除原因
    excluded_df.loc[df[species_col].isna() | (df[species_col] == ""),
                    "exclude_reason"] = "taxon_clean 为空"

    excluded_df.loc[(df[bone_col].isna()) | (df[bone_col] == "") |
                    (df[bone_col] == "unidentified"),
                    "exclude_reason"] = "element_clean 无效"

    # ========= 2) 开始计算 MNI =========
    records = []

    for species, df_s in df_valid.groupby(species_col):

        bone_stats = []

        for bone, df_b in df_s.groupby(bone_col):

            left = (df_b[side_col] == "左").sum()
            right = (df_b[side_col] == "右").sum()

            # 无侧性骨骼
            if left == 0 and right == 0:
                total = len(df_b)
                mni_candidate = total
            else:
                total = left + right
                mni_candidate = max(left, right)

            bone_stats.append({
                "bone": bone,
                "left": int(left),
                "right": int(right),
                "total": int(total),
                "mni_candidate": int(mni_candidate)
            })

        if not bone_stats:
            records.append({
                "species": species,
                "mni": 0,
                "mni_bone": None,
                "mni_left": 0,
                "mni_right": 0,
                "mni_total": 0,
            })
            continue

        # 找出 MNI 值最大的一行
        bone_df = pd.DataFrame(bone_stats)
        idx = bone_df["mni_candidate"].idxmax()
        best = bone_df.loc[idx]

        records.append({
            "species": species,
            "mni": best["mni_candidate"],
            "mni_bone": best["bone"],
            "mni_left": best["left"],
            "mni_right": best["right"],
            "mni_total": best["total"],
        })

    mni_df = pd.DataFrame(records)

    return mni_df, excluded_df
