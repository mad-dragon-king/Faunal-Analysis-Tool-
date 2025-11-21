# nisp_df.columns = ["species", "nisp"]
# mni.append({
#     "species": species,
#     "mni": best["mni_candidate"],
#     "mni_bone": best["bone"],
#     "mni_left": best["left"],
#     "mni_right": best["right"],
#     "mni_total": best["total"],
# })
# mne.append({
#     "species": species,
#     "bone_side": bone_side,
#     "mne": len(df_bs)
# })
import zhplot
import matplotlib.pyplot as plt
import numpy as np

def plot_nisp_mni_doughnuts(nisp_df, mni_df, figsize=(15, 10), min_pct=5):
    """
    绘制 NISP / MNI 环形饼图（并排），支持中文。
    小于 min_pct 的占比不会在环上显示，但会在图例里显示。
    """
    plt.rcParams['axes.unicode_minus'] = False
    plt.rcParams['font.sans-serif'] = ['SimHei']  # 中文字体

    fig, axes = plt.subplots(1, 2, figsize=figsize)

    # 生成更多颜色，避免重复
    num_species = max(len(nisp_df), len(mni_df))
    cmap = plt.get_cmap('tab20')  # 20色方案，可根据需求改成 tab20c, tab20b 等
    colors_nisp = [cmap(i % 20) for i in range(len(nisp_df))]
    colors_mni = [cmap(i % 20) for i in range(len(mni_df))]

    # ----------------
    # 1. NISP 环形
    # ----------------
    total_nisp = nisp_df["nisp"].sum()
    def autopct_func_nisp(pct):
        return ('%1.1f%%' % pct) if pct >= min_pct else ''
    wedges_nisp, texts_nisp, autotexts_nisp = axes[0].pie(
        nisp_df["nisp"],
        labels=[s if n/total_nisp*100 >= min_pct else '' for s, n in zip(nisp_df["species"], nisp_df["nisp"])],
        autopct=autopct_func_nisp,
        colors=colors_nisp,
        textprops={"fontsize": 10},
        labeldistance=1.12,
        pctdistance=0.75,
        startangle=90,
        wedgeprops={'width': 0.4}
    )
    axes[0].set_title("NISP")

    # ----------------
    # 2. MNI 环形
    # ----------------
    total_mni = mni_df["mni"].sum()
    def autopct_func_mni(pct):
        return ('%1.1f%%' % pct) if pct >= min_pct else ''
    wedges_mni, texts_mni, autotexts_mni = axes[1].pie(
        mni_df["mni"],
        labels=[s if n/total_mni*100 >= min_pct else '' for s, n in zip(mni_df["species"], mni_df["mni"])],
        autopct=autopct_func_mni,
        colors=colors_mni,
        textprops={"fontsize": 10},
        labeldistance=1.12,
        pctdistance=0.75,
        startangle=90,
        wedgeprops={'width': 0.4}
    )
    axes[1].set_title("MNI")

    # ----------------
    # 统一图例：显示所有物种及占比
    # ----------------
    legend_labels_nisp = [f"{s} ({n})" for s, n in zip(nisp_df["species"], nisp_df["nisp"])]
    legend_labels_mni = [f"{s} ({n})" for s, n in zip(mni_df["species"], mni_df["mni"])]
    # 可以选择只画一次图例
    fig.legend(
        legend_labels_nisp,  # 用 nisp 为例，也可以用 mni
        loc="lower center",
        bbox_to_anchor=(0.5, -0.01),
        ncol=min(5, len(legend_labels_nisp)),
        fontsize=10
    )

    plt.tight_layout()
    plt.subplots_adjust(bottom=0.22)

    return fig
