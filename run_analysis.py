import pandas as pd
import sys
from cleaning import clean_faunal_data
from nisp import calculate_nisp
from mne import calculate_mne
from mni import calculate_mni
from plot import plot_nisp_mni_doughnuts
import zhplot
import os

# 清洗后必须出现的列（cleaning.py 生成）
REQUIRED_CLEAN_COLUMNS = [
    "taxon",
    "skeletal_element",
    "side",
    "bone_completeness"
]


def safe_load(path):
    """稳健读取文件"""
    try:
        if path.lower().endswith((".xlsx", ".xls")):
            return pd.read_excel(path)
        else:
            return pd.read_csv(path)
    except Exception as e:
        print("\n❌ 无法读取文件：", path)
        print("错误信息：", str(e))
        sys.exit(1)


def check_clean_columns(df):
    """
    清洗后检查是否产生需要的 clean 列
    若不存在则自动创建，保证统计不会崩溃
    """
    missing = [c for c in REQUIRED_CLEAN_COLUMNS if c not in df.columns]

    if missing:
        print("\n⚠️ 清洗后以下关键字段缺失，将自动填为“未知”：")
        for col in missing:
            print(f"  - {col}")
            df[col] = "未知"

    return df


def safe_run(func, df, name):
    """包装统计函数，错误不会崩溃"""
    try:
        return func(df)
    except Exception as e:
        print(f"\n⚠️ {name} 计算失败（已跳过）。错误：{str(e)}")
        return pd.DataFrame()


def main(input_path):

    print("\n=== 🦴 动物考古统计程序开始运行 ===")

    # === Step 1: 稳健读取 ===
    df_raw = safe_load(input_path)
    print("✔ 数据读取成功")

    # === Step 2: 清洗（生成 *_clean 列） ===
    try:
        df_clean = clean_faunal_data(df_raw)
        print("✔ 数据清洗完成")
    except Exception as e:
        print("\n❌ 数据清洗阶段出错！")
        print("错误信息：", str(e))
        print("请检查表头是否符合 README 中的要求，例如：species, nisp, mni 等")
        # 终止程序
        raise RuntimeError("数据清洗失败，已停止执行。请修改表头或数据格式后重试。")


    # === Step 3: 检查清洗后的字段 ===
    df_clean = check_clean_columns(df_clean)

    # === Step 4: 统计计算（稳健） ===
    nisp, excluded_df = safe_run(calculate_nisp, df_clean, "NISP")
    mne = safe_run(calculate_mne, df_clean, "MNE")
    mni, excluded_df_mni = safe_run(calculate_mni, df_clean, "MNI")

    # === Step 5: 保存输出 ===
    if not nisp.empty:
        nisp.to_excel("result_nisp.xlsx", index=False)
        print("✔ NISP 已输出")

    if not excluded_df.empty:
        excluded_df.to_excel("result_excluded_nisp.xlsx", index=False)
        print("✔ excluded_NISP 已输出")

    if not mne.empty:
        mne.to_excel("result_mne.xlsx", index=False)
        print("✔ MNE 已输出")

    if not mni.empty:
        mni.to_excel("result_mni.xlsx", index=False)
        print("✔ MNI 已输出")

    if not excluded_df_mni.empty:
        excluded_df_mni.to_excel("result_excluded_mni.xlsx", index=False)
        print("✔ excluded_MNI 已输出")

    print("\n🎉 所有分析完成！文件已生成。\n")


    fig = plot_nisp_mni_doughnuts(nisp, mni)
    fig.savefig("nisp_mni_pies.png", dpi=600)

    print("\n🎉 图片绘制完成！文件已生成。\n")



# if __name__ == "__main__":
#     main(r"data_test2.xlsx")

if __name__ == "__main__":
    # default_file = r"data_test2.xlsx"
    default_file = r"data_test2.xlsx"

    while True:
        file_path = input(f"请输入要处理的 Excel 文件路径（回车使用默认: {default_file}）：").strip()
        if not file_path:  # 用户回车使用默认
            file_path = default_file

        # 替换反斜杠，避免转义问题
        file_path = file_path.replace("\\", "/")

        if os.path.exists(file_path) and os.path.isfile(file_path):#文件地址不要加引号
            break
        else:
            print(f"⚠️ 文件不存在，请重新输入有效路径：{file_path}")

    main(file_path)

