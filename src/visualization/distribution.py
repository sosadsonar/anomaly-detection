import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from src.constants.pre2025.provinces import REGIONS, PROVINCE_CODES
from src.utils.provinces import get_province_to_region_map

def calculate_statistics(scores):
    """
    Tính toán các thông số thống kê cho phổ điểm.
    """
    scores = scores.dropna()
    if scores.empty:
        return {}
        
    total = scores.count()
    failing = (scores <= 1.0).sum()
    return {
        'Tổng số dự thi': int(total),
        'Số thí sinh bị điểm liệt': int(failing),
        'Điểm Trung bình': float(scores.mean()),
        'Trung vị': float(scores.median()),
        'Độ lệch chuẩn': float(scores.std()),
        'Phương sai': float(scores.var()),
        'Độ xiên (Skewness)': float(scores.skew()),
        'Độ nhọn (Kurtosis)': float(scores.kurt())
    }

def plot_subject_histogram(df, subject_col, title, subject_type='tracnghiem_0.25'):
    """
    Vẽ histogram phổ điểm cho một môn học.
    Hỗ trợ deploy tích hợp Streamlit bằng cách trả về `fig`.
    
    subject_type: 
      - 'toan' / 'ngoaingu': step 0.2, bins -0.1 to 10.2
      - 'nguvan': step 0.25, bins 0 to 10.25 with labels dạng [0.0; 0.25)
      - 'tracnghiem_0.25': step 0.25, bins -0.15 to 10.35
    """
    if subject_col not in df.columns:
        return None, {}
        
    scores = df[subject_col].dropna()
    if scores.empty:
        return None, {}
        
    stats = calculate_statistics(scores)
    mean_val = stats.get('Điểm Trung bình', 0)
    
    fig, ax = plt.subplots(figsize=(15, 6))
    
    if subject_type in ['toan', 'ngoaingu']:
        bins = np.arange(-0.1, 10.3, 0.2)
        ticks = np.arange(0, 10.2, 0.2)
        
        counts, edges, bars = ax.hist(scores, bins=bins, edgecolor='black', color='skyblue')
        ax.bar_label(bars, fmt='%g', padding=3, rotation=90, fontsize=8)
        
        ax.axvline(x=mean_val, color='red', linestyle='-', linewidth=2, label=f'Trung bình: {mean_val:.2f}')
        ax.axvline(x=1.1, color='purple', linestyle='--', linewidth=2, label='Điểm liệt (1.0)')
        
        ax.set_xticks(ticks)
        ax.set_xticklabels([f'{t:.1f}' if t%1!=0 else f'{t:.0f}' for t in ticks], rotation=90)
        
    elif subject_type == 'nguvan':
        bins = np.arange(0, 10.25, 0.25)
        counts, edges, bars = ax.hist(scores, bins=bins, edgecolor='black', color='skyblue')
        ax.bar_label(bars, fmt='%g', padding=3, rotation=90, fontsize=8)
        
        x_labels = [f"[{bins[i]:.2f}; {bins[i+1]:.2f})" for i in range(len(bins)-1)]
        x_labels[-1] = "[9.75; 10] "
        x_pos = bins[:-1] + 0.125
        
        ax.set_xticks(x_pos)
        ax.set_xticklabels(x_labels, rotation=90)
        
        ax.axvline(x=mean_val, color='red', linestyle='-', linewidth=2, label=f'Trung bình: {mean_val:.2f}')
        ax.axvline(x=1.0, color='purple', linestyle='--', linewidth=2, label='Điểm liệt (1.0)')
        
    else: # Mặc định là trắc nghiệm 0.25
        bins = np.arange(-0.15, 10.35, 0.25)
        ticks = np.arange(0, 10.25, 0.25)
        
        counts, edges, bars = ax.hist(scores, bins=bins, edgecolor='black', color='skyblue')
        ax.bar_label(bars, fmt='%g', padding=3, rotation=90, fontsize=8)
        
        ax.axvline(x=mean_val, color='red', linestyle='-', linewidth=2, label=f'Trung bình: {mean_val:.2f}')
        ax.axvline(x=1.10, color='purple', linestyle='--', linewidth=2, label='Điểm liệt (1.0)')
        
        ax.set_xticks(ticks)
        ax.set_xticklabels([f'{t:.2f}' if t%1!=0 else f'{t:.0f}' for t in ticks], rotation=90)

    ax.margins(y=0.15)
    ax.legend(loc='upper right', framealpha=1, edgecolor='black')
    ax.set_title(f'Phổ điểm môn {title}')
    ax.set_xlabel('Mức điểm')
    ax.set_ylabel('Số lượng thí sinh')
    ax.grid(axis='y', alpha=0.75, linestyle='--')
    
    fig.tight_layout()
    return fig, stats


def plot_national_boxplot(df, available_subjects):
    """
    Vẽ Box Plot toàn quốc cho các phần phân bố điểm.
    """
    valid_subjects = [sub for sub in available_subjects if sub in df.columns]
    if not valid_subjects:
        return None
        
    fig, ax = plt.subplots(figsize=(15, 8))
    sns.boxplot(data=df[valid_subjects], palette='Set2', ax=ax)
    
    ax.set_title('Box Plot Cả Nước - Phân Bố Điểm Số Các Môn Thi', fontsize=16)
    ax.set_ylabel('Điểm số')
    ax.set_xlabel('Môn thi')
    ax.set_ylim(-1, 11)
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    
    fig.tight_layout()
    return fig


def plot_regional_boxplot(df, available_subjects):
    """
    Vẽ Box Plot cho 7 vùng kinh tế.
    """
    valid_subjects = [sub for sub in available_subjects if sub in df.columns]
    if not valid_subjects:
        return None

    PROVINCE_TO_REGION = get_province_to_region_map(REGIONS)
    df_copy = df.copy()
    
    if 'VungKinhTe' not in df_copy.columns:
        df_copy['MaTinh'] = df_copy['SBD'].astype(str).str.zfill(8).str[:2]
        df_copy['VungKinhTe'] = df_copy['MaTinh'].map(PROVINCE_TO_REGION)
        
    region_names = list(REGIONS.keys())
    
    fig, axes = plt.subplots(nrows=7, ncols=1, figsize=(15, 45))
    if sum(1 for _ in axes) == 0:
        return None
        
    for i, region in enumerate(region_names):
        region_df = df_copy[df_copy['VungKinhTe'] == region]
        ax = axes[i]
        
        if not region_df.empty:
            sns.boxplot(data=region_df[valid_subjects], ax=ax, palette='Set2')
            ax.set_title(f'Vùng: {region} (Số thí sinh: {len(region_df):,})', fontsize=14, fontweight='bold', color='darkblue')
            ax.set_xlabel('Môn thi', fontsize=12)
        else:
            ax.text(0.5, 0.5, 'Không có cấu hình dữ liệu cho vùng này', horizontalalignment='center', verticalalignment='center', transform=ax.transAxes)
            ax.set_title(f'Vùng: {region}', fontsize=14, fontweight='bold')
            ax.set_xlabel('')
            
        ax.set_ylabel('Điểm', fontsize=12)
        ax.grid(axis='y', linestyle='--', alpha=0.7)
        ax.set_ylim(-1, 11)
        ax.tick_params(axis='x', rotation=0)

    fig.tight_layout()
    return fig


def plot_province_comparison_boxplot(df, target_subject):
    """
    Vẽ Box Plot phân tích so sánh chi tiết các tỉnh trong từng vùng kinh tế cho một môn học cụ thể.
    """
    if target_subject not in df.columns:
        return None

    PROVINCE_TO_REGION = get_province_to_region_map(REGIONS)
    df_subject = df.copy()
        
    df_subject['MaTinh'] = df_subject['SBD'].astype(str).str.zfill(8).str[:2]
    df_subject['VungKinhTe'] = df_subject['MaTinh'].map(PROVINCE_TO_REGION)
    df_subject = df_subject.dropna(subset=[target_subject, 'MaTinh', 'VungKinhTe'])
    df_subject['TenTinh'] = df_subject['MaTinh'].map(PROVINCE_CODES)
    
    region_names = list(REGIONS.keys())
    
    fig, axes = plt.subplots(nrows=7, ncols=1, figsize=(15, 45))
    
    for i, region in enumerate(region_names):
        ax = axes[i]
        
        codes_in_region = REGIONS[region]
        names_in_region = [PROVINCE_CODES.get(c, c) for c in codes_in_region]
        
        region_df = df_subject[df_subject['VungKinhTe'] == region]
        
        if not region_df.empty:
            sns.boxplot(x='TenTinh', y=target_subject, hue='TenTinh', data=region_df, ax=ax, order=names_in_region, palette='pastel', legend=False)
            ax.set_title(f'Vùng: {region} (Tổng bài thi: {len(region_df):,})', fontsize=14, fontweight='bold', color='darkgreen')
            ax.set_xlabel('Tỉnh / Thành phố', fontsize=12)
        else:
            ax.text(0.5, 0.5, 'Không có dữ liệu', horizontalalignment='center', verticalalignment='center', transform=ax.transAxes)
            ax.set_title(f'Vùng: {region}', fontsize=14, fontweight='bold', color='darkred')
            ax.set_xlabel('')
            
        ax.set_ylabel(f'Điểm {target_subject}', fontsize=12)
        ax.grid(axis='y', linestyle='--', alpha=0.7)
        ax.set_ylim(-1, 11)
        ax.tick_params(axis='x', rotation=15)

    fig.suptitle(f'PHÂN TÍCH ĐIỂM MÔN {target_subject.upper()}: SO SÁNH GIỮA CÁC TỈNH TRONG TỪNG VÙNG KINH TẾ', fontsize=18, fontweight='bold', y=0.99)
    fig.tight_layout(rect=[0, 0, 1, 0.98])
    return fig
